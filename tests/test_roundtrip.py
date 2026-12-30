import importlib.util
import pathlib

P = pathlib.Path(__file__).resolve().parents[1] / "skills/localization-engineer-agent/scripts/roundtrip.py"
spec = importlib.util.spec_from_file_location("roundtrip", P)
rt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rt)

SRC = {"a.next": "Next", "b.close": "Close", "c.brand": "Acme"}


def test_worksheet_only_missing_and_no_keys():
    text, mapping = rt.worksheet(SRC, {"fr": {"a.next": "Suivant"}}, "fr")
    assert "a.next" not in text and "b.close" not in text
    assert mapping == {"1": "b.close", "2": "c.brand"}
    assert text.startswith("1 | Close")


def test_parse_forgiving():
    reply = "Sure, here you go:\n1. Fermer\n- **2)** Acme\n3 |  Extra\n"
    assert rt.parse_reply(reply) == {"1": "Fermer", "2": "Acme", "3": "Extra"}


def test_import_never_overwrites_and_reports_missing():
    trans = {"fr": {"b.close": "Fermer (human)"}}
    res = rt.do_import("1 | Fermer", {"1": "b.close", "2": "c.brand"}, trans, "fr")
    assert trans["fr"]["b.close"] == "Fermer (human)"
    assert res["skipped"] == 1 and res["missing"] == ["2"]


def test_audit_flags_missing_orphans_and_same():
    rep = rt.audit(SRC, {"fr": {"a.next": "Next", "c.brand": "Acme", "old.key": "x"}}, keep=["Acme"])
    assert rep["fr"]["missing"] == ["b.close"]
    assert rep["fr"]["orphans"] == ["old.key"]
    assert rep["fr"]["same_as_source"] == ["a.next"]


def test_strict_audit_exit_code(tmp=None):
    import json, tempfile, os
    d = tempfile.mkdtemp()
    s, t = os.path.join(d, "s.json"), os.path.join(d, "t.json")
    json.dump(SRC, open(s, "w")); json.dump({"fr": {}}, open(t, "w"))
    assert rt.main(["audit", s, t, "--strict"]) == 1
    assert rt.main(["audit", s, t]) == 0


def _in_empty_dir(body):
    import os
    import tempfile
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            assert not os.path.exists(".crew")
            body(tmp)
        finally:
            os.chdir(old)


def test_runs_with_no_crew_folder():
    import contextlib, io
    def body(tmp):
        with contextlib.redirect_stdout(io.StringIO()):
            test_strict_audit_exit_code()
    _in_empty_dir(body)


def test_rerun_of_only_the_gaps_reports_nothing_missing():
    mapping = {"1": "b.close", "2": "c.brand"}
    trans = {}
    first = rt.do_import("1 | Fermer", mapping, trans, "fr")
    assert first["missing"] == ["2"]
    second = rt.do_import("2 | Acme", mapping, trans, "fr")
    assert second["missing"] == [] and second["filled"] == 1


def test_audit_command_lists_orphans_and_cells_equal_to_source():
    import contextlib, io, json, tempfile, os
    with tempfile.TemporaryDirectory() as d:
        s, t = os.path.join(d, "s.json"), os.path.join(d, "t.json")
        json.dump(SRC, open(s, "w"))
        json.dump({"fr": {"a.next": "Next", "old.key": "x"}}, open(t, "w"))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rt.main(["audit", s, t])
    out = buf.getvalue()
    assert "orphan old.key" in out and "same as source a.next" in out
