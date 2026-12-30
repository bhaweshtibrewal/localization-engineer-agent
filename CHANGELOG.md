# Changelog

All notable changes to Localization Engineer Agent are listed here. Versions follow semantic versioning.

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
