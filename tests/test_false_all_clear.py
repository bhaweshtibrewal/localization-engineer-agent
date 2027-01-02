"""Hard inputs that once gave a false "all good" or put a text under the wrong key."""
import contextlib
import importlib.util
import io
import json
import pathlib
import tempfile

P = pathlib.Path(__file__).resolve().parents[1] / "skills/localization-engineer-agent/scripts/roundtrip.py"
spec = importlib.util.spec_from_file_location("roundtrip", P)
rt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rt)


class Folder:
    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
        return self

    def __exit__(self, *a):
        self.tmp.cleanup()

    def put(self, name, body):
        data = body if isinstance(body, (str, bytes)) else json.dumps(body, ensure_ascii=False)
        (self.dir / name).write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))

    def run(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = rt.main([str(self.dir / a) if "." in a else a for a in args])
        return code, out.getvalue()

    def get(self, name):
        return json.loads((self.dir / name).read_text(encoding="utf-8"))


SOURCE = {"a": "Steps:\n2. press go", "b": "Hello {name}"}


def test_a_line_break_in_a_text_stays_under_its_key():
    with Folder() as f:
        f.put("s.json", SOURCE)
        f.run("worksheet", "s.json", "t.json", "fr", "w.txt", "m.json")
        sheet = (f.dir / "w.txt").read_text(encoding="utf-8")
        assert len(sheet.splitlines()) == 2, sheet
        f.put("r.txt", sheet.replace("Steps:", "Etapes :").replace("press go", "appuyez").replace("Hello", "Bonjour"))
        code, text = f.run("import", "r.txt", "m.json", "t.json", "fr")
        assert code == 0 and f.get("t.json")["fr"] == {"a": "Etapes :\n2. appuyez", "b": "Bonjour {name}"}, f.get("t.json")


def test_a_written_backslash_n_comes_back_as_it_was():
    for text in ("a\\nb", "a\nb", "a\r\nb", "C:\\new"):
        assert rt.from_line(rt.to_line(text)) == text.replace("\r\n", "\n"), text


def test_a_reply_that_breaks_the_lines_itself_is_not_imported():
    with Folder() as f:
        f.put("m.json", {"1": "a", "2": "b"})
        f.put("r.txt", "1 | Etapes :\n2. appuyez\n2 | Bonjour {name}\n")
        code, text = f.run("import", "r.txt", "m.json", "t.json", "fr")
        assert code == 1 and "b" not in f.get("t.json")["fr"] and "two different texts" in text, text
        f.put("r.txt", "1 | Etapes :\nappuyez\n2 | Bonjour\n9 | ?\n")
        code, text = f.run("import", "r.txt", "m.json", "u.json", "fr")
        assert code == 1 and "no number: appuyez" in text and "not in the map: 9" in text, text


def test_nested_files_are_refused():
    with Folder() as f:
        f.put("s.json", {"c": {"x": "Hi"}})
        f.put("flat.json", {"c.x": "Hi"})
        f.put("t.json", {"fr": {"c": {"x": "Salut"}}})
        for args in (("worksheet", "s.json", "no.json", "fr", "w.txt", "m.json"), ("audit", "flat.json", "t.json")):
            code, text = f.run(*args)
            assert code == 2 and "is not a text" in text, text


def test_audit_compares_placeholders():
    cases = {"Hello {name}": "Bonjour {nom}", "Pay {0}": "Payer", "Pay %.2f": "Payer", "%1$s of %2$s": "%1$s",
             "Hi %@": "Salut", "{{count}} left": "reste", "{n, plural, one {# {unit}} other {# {unit}}}": "{n} choses"}
    for src, fr in cases.items():
        with Folder() as f:
            f.put("s.json", {"k": src})
            f.put("t.json", {"fr": {"k": fr}})
            code, text = f.run("audit", "s.json", "t.json", "--strict")
            assert code == 1 and "placeholders differ k" in text, (src, text)


def test_good_placeholders_pass():
    for src, fr in (("%1$s of %2$s", "%2$s, %1$s"), ("100% sure", "100 % de"), ("{n, plural, one {file} other {files}}",
                    "{n, plural, one {fichier} many {fichiers} other {fichiers}}"), ("a {b} {{c}}", "{{c}} {b}")):
        assert rt.placeholders(src) == rt.placeholders(fr), (src, fr)


def test_nothing_checked_is_exit_2():
    with Folder() as f:
        f.put("s.json", SOURCE)
        f.put("none.json", {})
        f.put("t.json", {"fr": {"a": "x", "b": "{name}"}})
        f.put("keep.txt", "\n\n")
        for args in (("audit", "s.json", "gone.json", "--strict"), ("audit", "s.json", "none.json", "--strict"),
                     ("audit", "none.json", "t.json"), ("audit", "gone.json", "t.json"), ("audit", "s.json", "t.json", "--strct"),
                     ("audit", "s.json", "t.json", "--keep", "keep.txt"), ("audit", "s.json", "t.json", "--keep"),
                     ("worksheet", "none.json", "t.json", "fr", "w.txt", "m.json")):
            code, text = f.run(*args)
            assert code == 2 and "stopped" in text, (args, code, text)


def test_keep_list_from_a_spreadsheet_in_any_case():
    with Folder() as f:
        f.put("s.json", {"a": "Acme", "b": "Total"})
        f.put("t.json", {"fr": {"a": "Acme", "b": "Total"}})
        for enc in ("utf-8-sig", "utf-16"):
            f.put("keep.txt", " acme \r\nTOTAL\r\n".encode(enc))
            code, text = f.run("audit", "s.json", "t.json", "--keep", "keep.txt")
            assert code == 0 and "same as source 0" in text, text


def test_overwrite_keeps_the_old_file():
    with Folder() as f:
        f.put("m.json", {"1": "a"})
        f.put("t.json", {"fr": {"a": "by a person"}})
        f.put("r.txt", "1 | machine\n")
        code, text = f.run("import", "r.txt", "m.json", "t.json", "fr", "--overwrite")
        backups = list(f.dir.glob("t.json.*.bak"))
        assert code == 0 and len(backups) == 1 and "by a person" in backups[0].read_text(encoding="utf-8"), text


def test_more_ways_to_write_a_placeholder_are_compared():
    for src in ("{{value, number}} left", "Hi {}", "{price:.2f} each", "{{{raw}}} sent", "Hi {user-name}", "{ {name} } left", "{0:N2} paid", "{{user-name}}"):
        assert rt.placeholders(src) and rt.placeholders(src) == rt.placeholders("x " + src), src
        rep = rt.audit({"k": src}, {"fr": {"k": "rien"}})
        assert rep["fr"]["placeholders"] == ["k"], src
    assert rt.placeholders("Write {one or two words} here") == []


def test_a_star_that_belongs_to_the_text_stays():
    got = rt.parse_reply("1 | Correo *\n2 | * obligatorio\n3 | **Fermer**\n**4.** Oui\n**5 | Non**\n6 | **Gras** fin\n- **7)** *Aide*\n**8 | Prix ***\n")
    assert got == {"1": "Correo *", "2": "* obligatorio", "3": "Fermer", "4": "Oui", "5": "Non", "6": "**Gras** fin", "7": "Aide", "8": "Prix *"}, got


def test_a_line_after_the_last_number_is_named():
    with Folder() as f:
        f.put("m.json", {"1": "a"})
        f.put("r.txt", "Here you go:\n1 | Etapes :\nappuyez\n")
        code, text = f.run("import", "r.txt", "m.json", "t.json", "fr")
        assert code == 0 and "after the last number: appuyez" in text, text


def test_an_empty_source_text_needs_no_translation():
    src = {"a": "", "b": "Hi", "c": " "}
    assert rt.worksheet(src, {}, "fr") == ("1 | Hi\n", {"1": "b"})
    rep = rt.audit(src, {"fr": {"a": "", "b": "Salut"}})["fr"]
    assert rep["missing"] == [] and rep["same_as_source"] == [], rep


def test_a_line_with_only_stars_fills_nothing():
    trans = {}
    assert rt.do_import("1 | **\n2 | Oui\n", {"1": "a", "2": "b"}, trans, "fr")["missing"] == ["1"] and trans == {"fr": {"b": "Oui"}}
