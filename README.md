<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Localization Engineer Agent: Translate your app with a language model and know that no string was missed. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Localization Engineer: translate your app and see what was missed

AI agent skill for any AI assistant or agent.

<h3>Translate your app with a language model and know that no string was missed.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.4" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/localization-engineer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of roundtrip.py: a cut-off reply is caught with the missing number, then a second pass fills the gap." width="100%"></picture></p>

</div>

**Localization Engineer Agent** is a free, open-source AI agent skill. It translates a site or app's strings with a language model and proves every answer landed on the right key. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>A missing string fails the build</h3>

<img align="right" src="assets/row-1.svg" alt="A missing string fails the build: a captured run" width="470">

In strict mode it lists each missing key and exits with an error, so the gap never ships.

<br clear="all">

<h3>Words the model left in English</h3>

<img align="right" src="assets/row-2.svg" alt="Words the model left in English: a captured run" width="470">

It counts cells that match the source. List the terms that should match and only the rest are counted.

<br clear="all">

<h3>Layout is measured per language</h3>

<img align="right" src="assets/row-3.svg" alt="Layout is measured per language: quoted from the worked example" width="470">

A label that wraps can hide its own overflow, so it measures each language and not only the screen.

<br clear="all">

**What it won't do:** writing the source text (use the [UX Writer Agent](https://github.com/bhaweshtibrewal/ux-writer-agent)) or translating marketing pages as new copy (use the [Content Writer Agent](https://github.com/bhaweshtibrewal/content-writer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

- Audits source and translation files: missing keys, orphan keys and cells still equal to the source text.
- Builds a numbered worksheet per language with only the lines that language lacks, plus a saved map from numbers to keys.
- Imports the model's reply with a forgiving parser and a strict number match, and never overwrites a filled line.
- Counts each reply against that language's own gap, so a cut-off answer shows up at once.
- Adds a build gate that fails on any missing translation, and proves it goes red once.
- Checks that the translated page keeps its type styles and measures overflow per language.
- **Self-setup.** On first use it reads `.crew/profile.md` and `.crew/localization-engineer-agent.md`, detects what it
  can and asks at most 5 questions with defaults (never a secret, never over your edits).

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/localization-engineer-agent
cd localization-engineer-agent/examples
python3 ../skills/localization-engineer-agent/scripts/roundtrip.py audit en.json today.json --strict
python3 ../skills/localization-engineer-agent/scripts/roundtrip.py worksheet en.json app.json es es.txt map.json
python3 ../skills/localization-engineer-agent/scripts/roundtrip.py import reply1.txt map.json app.json es
python3 ../skills/localization-engineer-agent/scripts/roundtrip.py worksheet en.json app.json es es2.txt map2.json
python3 ../skills/localization-engineer-agent/scripts/roundtrip.py import reply2.txt map2.json app.json es
python3 ../skills/localization-engineer-agent/scripts/roundtrip.py audit en.json kept.json --keep keep.txt
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/localization-engineer-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only localization-engineer-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

Install it and ask for a task. The first time, it looks for `.crew/profile.md` (facts every crew member shares) and
`.crew/localization-engineer-agent.md` (this role's answers). If they are missing it detects what it can from your
project, asks at most 5 short questions with a default for each and shows what it will save before saving it. Say
"skip" to use the defaults and get the task done now, or "reconfigure" later to change the answers. It never stores a
secret (only the name of an environment variable) and never overwrites a line you edited.

## How it works

1. The skill is one folder: `skills/localization-engineer-agent/SKILL.md`.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers or quotes.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- Translating UI or site strings into new languages with a model.
- Finding out why parts of a translated page still show the source language.
- Making the build fail when a translation is missing.
- Finding stale translations after the source text changed.
- Fixing layouts that break in one language.

## Example prompts

```text
Here are our English strings and the French and German files. Find what is missing, run the numbered round trip for
Portuguese and add a build check that fails when any language has a gap.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Localization Engineer Agent is one folder in the open Agent Skills format (`skills/localization-engineer-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/localization-engineer-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install localization-engineer-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/localization-engineer-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only localization-engineer-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/localization-engineer-agent
mkdir -p ~/.agents/skills && cp -R localization-engineer-agent/skills/localization-engineer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Localization Engineer Agent?

Localization Engineer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It translates a site or app's strings with a language model and proves every answer landed on the right key.

### Does Localization Engineer Agent work with my AI assistant?

Yes. Localization Engineer Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Localization Engineer Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Localization Engineer Agent installed?

Run `npx skills add bhaweshtibrewal/localization-engineer-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Localization Engineer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install localization-engineer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/localization-engineer-agent
/plugin install localization-engineer-agent@localization-engineer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/localization-engineer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/localization-engineer-agent
cp -R localization-engineer-agent/skills/localization-engineer-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/localization-engineer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/localization-engineer-agent/SKILL.md  the workflow (Agent Skills format)
AGENTS.md                         the same workflow for other agents
skills/localization-engineer-agent/references/   prompt template, layout checklist, key strategy
skills/localization-engineer-agent/scripts/roundtrip.py   worksheet, import and audit
tests/                            plain-assert tests (python3 tests/run_all.py)
skills/localization-engineer-agent/references/   prompt template, layout checklist, key strategy
skills/localization-engineer-agent/scripts/roundtrip.py   worksheet, import and audit
tests/                            plain-assert tests (python3 tests/run_all.py)
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/localization-engineer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/localization-engineer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Localization%20Engineer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/localization-engineer-agent/edit/main/skills/localization-engineer-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Localization Engineer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
