# Changelog

All notable changes to Localization Engineer Agent are listed here. Versions follow semantic versioning.

## v0.5.5

Run the audit again when your texts use {{value, number}}, {} or {price:.2f}: a lost one was not reported.

- Fixed: the audit in `roundtrip.py` did not see placeholders such as {}, {user-name}, {price:.2f}, {{value, number}} and {{{raw}}}. A translation without them passed.
- Fixed: the import took away a star that belongs to the text, as in "Email *". Only the stars a chat adds for bold are taken off now.
- Fixed: a line after the last number of a reply was dropped without a word. It is now named.
- Fixed: an empty source text was asked for in each worksheet and reported as missing for ever.
- Fixed: a numbered line with only stars counted as filled.

## v0.5.4

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.3

- The page has a new title: "Localization Engineer: translate your app and see what was missed". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.2

**If you ran `worksheet` twice with the same file names after your source texts changed, check the translations that came from the reply to the first sheet: the numbers may have moved, so a text can stand under the wrong key.**

- Fixed: `worksheet` wrote over an earlier worksheet and map. It now stops when one of the two exists. Give both new names for each round. The commands in the README do that now.
- Fixed: a text with thousands of open braces made the audit very slow.
- Fixed: lines of a reply that were not imported went to your screen with hidden characters and screen control codes. They are taken out.

## v0.5.1

Fixes to `roundtrip.py`. If a source text of yours holds a line break, check the keys around it in every language you imported before.

- Fixed: a source text with a line break was split in the worksheet, so its second line could be saved as the translation of another key. A line break is now written as `\n` and turned back on import.
- Fixed: a reply that gives two texts for one number was imported with the first one. That number is now left out and named. Lines without a number between numbered lines are named too.
- Fixed: a nested language file was turned into a line such as `{'x': 'Hi'}`. It is now refused with exit 2.
- Fixed: a translation that lost or renamed a placeholder passed `audit --strict`. The audit now compares `{name}`, `{0}`, `%s`, `%1$s`, `%.2f`, `%@` and ICU arguments.
- Fixed: `audit --strict` passed when the translations file was missing or held no language, and an option with a typo was ignored. Both are now exit 2.
- The list of terms to keep is read in any case and with the mark Excel adds. An empty list stops the run.
- `--overwrite` keeps the old translations file as a dated copy.

## v0.5.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.4.0

- `references/whatsapp-and-sms.md`: the WhatsApp and SMS rules this job needs, from the official sources with the date they were read. The workflow links it.
- The skill description uses more of the words people say for this job, so an agent finds it for an everyday request.
- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.3.0

- Fixed `roundtrip.py import`: re-running only the missing numbers no longer reports already filled lines as missing (exit 0). `audit` now lists orphan keys and cells equal to the source, as SKILL.md promises.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `localization-engineer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
