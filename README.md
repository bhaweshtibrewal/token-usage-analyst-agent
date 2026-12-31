<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Token Usage Analyst Agent: See why this week of AI agent work cost more than the last, in causes that add up. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Token Usage Analyst: know why your AI bill went up

AI token usage tracker: an AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>See why this week of AI agent work cost more than the last, in causes that add up.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.7.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/token-usage-analyst-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of usage_meter.py: five days cost $11.84 against $4.70, with the difference split into causes and the dearest session named." width="100%"></picture></p>

</div>

**Token Usage Analyst Agent** is a free, open-source AI agent skill. It says why this week of AI agent work cost more than the last, in dollars per cause, with a read-only meter and a command beside every figure. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>What one task cost</h3>

<img align="right" src="assets/row-1.svg" alt="What one task cost: a captured run" width="470">

Pick a run or a task and get the cost of each kind of token, with the date the prices were read.

<br clear="all">

<h3>The files every run reads again</h3>

<img align="right" src="assets/row-2.svg" alt="The files every run reads again: a captured run" width="470">

It names the files read by three or more runs, so you know what to split first.

<br clear="all">

<h3>It stays inside your project</h3>

<img align="right" src="assets/row-3.svg" alt="It stays inside your project: a captured run" width="470">

Transcripts from a folder you did not name are skipped. No match gives "no data", not a guess.

<br clear="all">

**What it won't do:** ranking what to save in dollars (use the [Token Optimization Lead Agent](https://github.com/bhaweshtibrewal/token-optimization-lead-agent)) or taking one dear run apart (use the [Usage Metering Engineer Agent](https://github.com/bhaweshtibrewal/usage-metering-engineer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**This week cost twice as much. Why?** One command in your project folder:

```text
$ python3 scripts/usage_meter.py compare
COST MORE: about $11.84 against $4.70 (+152%), worth at list price, not a bill
  2026-09-06 to 2026-09-10: 158 calls in 7 runs on 5 days
  2026-09-01 to 2026-09-05: 82 calls in 7 runs on 5 days

WHERE THE DIFFERENCE OF +$7.14 COMES FROM
      +$4.36  calls per run
      +$2.08  context sent again with every call
      +$0.40  dearer or cheaper models and cache time
      +$0.26  text written to the cache
...
  without day07-acme this period is $3.70 (-21%). One session, not a habit: look at that one
```

Shortened, from the invented logs in `examples/acme` (five days against five). The causes add up to the difference. Prices are dated list
prices and not your bill. It cannot see whether the work was worth it. `--save weeks.csv` keeps one line per week. `report` puts it on one page: the week, the dearest session with
its dearest ten minutes and the moment its context grew too large, then one change.

**Which of the three?** What to save first over everything: [Token Optimization Lead](https://github.com/bhaweshtibrewal/token-optimization-lead-agent). Why this week cost
more than the last: [Token Usage Analyst](https://github.com/bhaweshtibrewal/token-usage-analyst-agent). What happened inside one run:
[Usage Metering Engineer](https://github.com/bhaweshtibrewal/usage-metering-engineer-agent).

**No week before?** `why` shows which part of one period is out of line:

```text
$ python3 scripts/usage_meter.py why
[ok] helpers against the main session: 2% of cost
[LOOK] cache writes: 60% of cost
    threshold 40%
    do: look for a break, a model switch or many short sessions with a large start; clear or hand over before a break
[LOOK] starting load of a session (median): 38,010 tokens
[LOOK] calls above 200,000 tokens of context: 15% of 240 calls
[ok] largest tool results: Bash 4,000 tokens, 0 over 10,000
```

Shortened, from the invented logs in `examples/acme`. Eight splits, each with a threshold and one change to try. It reads Claude
Code logs of this folder only and never prints text. It cannot see pictures or whether a run was needed.

The skill shows where the tokens of your AI agents go. It:

1. **Compares two weeks.** `scripts/usage_meter.py compare` splits the difference into causes that add up and names the session behind it.
   Without an earlier week, `why` prints eight splits, each with a threshold and a first change.
2. Weighs every token by its list price, because cached tokens look huge and cost little.
3. Counts daily, weekly, per task tag, per run and the files many runs read.
4. Counts one API call once, also when it is logged on several lines or copied by a resumed session.
5. Keeps to the project you name. A session belongs to the folder it started in.
6. Adds an optional cost view from a dated price table, still printed per kind of token.
7. Turns team rules (a hard context limit, whole-suite test runs, messages between agents) into flags you set.

It never prints transcript text and never says all is fine when nothing was read. Run the tests with
`python3 -I tests/run_all.py`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/token-usage-analyst-agent
cd token-usage-analyst-agent/examples
python3 ../skills/token-usage-analyst-agent/scripts/usage_meter.py compare --transcripts acme --all-projects --days 5 --until 2026-09-10 | head -18
python3 ../skills/token-usage-analyst-agent/scripts/usage_meter.py run invoice-fix --transcripts logs/ --scope /work/app --prices prices.json
python3 ../skills/token-usage-analyst-agent/scripts/usage_meter.py carried --transcripts logs/ --scope /work/app
python3 ../skills/token-usage-analyst-agent/scripts/usage_meter.py daily --transcripts logs/ --scope /work/other
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/token-usage-analyst-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add token-usage-analyst -- npx -y bhaweshtibrewal-crew --only token-usage-analyst-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get the comparison of two weeks first, before any question. Then the skill reads `.crew/profile.md` (shared by every crew member) and
`.crew/token-usage-analyst-agent.md` if they exist and asks at most 2 short questions with defaults: which other project folders count and
at what size a session is too long. Skip any question, or say "reconfigure" later. No secrets are stored, only
environment variable names.

## How it works

1. The skill is one folder: `skills/token-usage-analyst-agent/SKILL.md` plus 6 reference files and one script that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one Python script (standard library, no network, reads only): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Counts only: numbers, ids, tags, file names and tool names. Transcript text is never shown or saved.
- If the meter did not print it, it does not go in the report. "No data" and "not measured" are answers.
- The four kinds of token (fresh input, cache write, cache read, output) stay apart. Compare them only by cost, as the script does.
- A share of cost uses list prices with a date. It is "worth about", never "your bill" (`references/unused-and-list-price.md`).
- Thresholds are rules of thumb. Say so when one decides something.
- Only projects in scope. A session belongs to the folder it started in.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Where do my tokens go?"
- "Why did this week cost so much more?"
- "What did this one session cost?"
- "Write this week's token report."
- "Which files get read in full by many runs?"
- "How good are our cache hits?"

## Example prompts

```text
Run the meter on this project and tell me the one split that is most out of line.
Compare this month with last month: same eight splits, only what moved.
What did the task [invoice-fix] use, per kind of token? Show the command.
Write the weekly report with a command beside every table.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Token Usage Analyst Agent is one folder in the open Agent Skills format (`skills/token-usage-analyst-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install token-usage-analyst-agent@bhaweshtibrewal` or copy `skills/token-usage-analyst-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/token-usage-analyst-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/token-usage-analyst-agent
mkdir -p ~/.agents/skills && cp -R token-usage-analyst-agent/skills/token-usage-analyst-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Token Usage Analyst Agent?

Token Usage Analyst Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It shows where the tokens of your AI agents go, which part is out of line and what to try first, with a read-only meter and a command beside every figure.

### Is Token Usage Analyst Agent a Claude skill?

Yes. Token Usage Analyst Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Token Usage Analyst Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Token Usage Analyst Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/token-usage-analyst-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Token Usage Analyst Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Token Usage Analyst Agent installed?

Run `npx skills add bhaweshtibrewal/token-usage-analyst-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Token Usage Analyst Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install token-usage-analyst-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/token-usage-analyst-agent
/plugin install token-usage-analyst-agent@token-usage-analyst-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/token-usage-analyst-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/token-usage-analyst-agent
cp -R token-usage-analyst-agent/skills/token-usage-analyst-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/token-usage-analyst-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/token-usage-analyst-agent/SKILL.md          the workflow (Agent Skills format)
skills/token-usage-analyst-agent/scripts/usage_meter.py  the read-only meter
tests/                            offline tests and invented fixtures: python3 -I tests/run_all.py
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, tests, gitleaks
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
pip install skills-ref && agentskills validate skills/token-usage-analyst-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/token-usage-analyst-agent/issues/new?template=agent-got-it-wrong.yml&agent=Token%20Usage%20Analyst%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/token-usage-analyst-agent/edit/main/skills/token-usage-analyst-agent/SKILL.md), change it and press the green button. GitHub makes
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

Token Usage Analyst Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
