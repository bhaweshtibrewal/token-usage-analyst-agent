# Changelog

All notable changes to Token usage analyst are listed here. Versions follow semantic versioning.

## v0.7.4

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.7.3

- The page has a new title: "Token Usage Analyst: know why your AI bill went up". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.7.2

- Fixed: names of models, files and folders from a log went to your screen with control codes and invisible characters. They are taken out now.

## v0.7.1

- New: `usage_meter.py report` puts on one page what took two agents before: the week against the last in short, the dearest session with its dearest ten minutes and the moment its context passed 200,000 tokens, then one change. `compare` and `why` are the same as before.

## v0.7.0

- New: `usage_meter.py compare` sets the last days against the same number before and splits the difference in dollars into seven
  causes that add up to it. It names the dearest sessions, says what the week would have been without the first one and calls a
  change under 10% "about the same". `--save` keeps one line per period.
- Changed: comparing weeks is now this agent's one job. `why` stays for the case without an earlier week.
- One line says which of the three token agents to open for which question.

## v0.6.0

- New: `usage_meter.py why` prints eight splits, each with a threshold and the change that fits: helpers against the main
  session, the heaviest sessions, cache writes, starting load, calls above the warn line, large tool results, files many runs
  read and top effort. `references/why-thresholds.md` explains them.
- New: run it with no options. It reads Claude Code's folder for the project you are in. `--all-projects` reads everything.
- Fixed: a session that ran one command in another folder lost everything after that command, without a word. It is now
  counted whole and the note says how many lines ran elsewhere.
- Fixed: when one call was logged on several lines, the first, partial output count was kept. The last one counts now.
- Fixed: a resumed session that copied earlier lines into a second file was counted twice.
- Fixed: `weekly` put a session of two weeks in the first week only.
- Fixed: a mistyped id in `run` printed zeros and ended as fine. It now says no run has that id (exit code 1).
- Fixed: "no data" ended with exit code 0 when no file was in scope. It is 2 now and says how many files were read.
- Fixed: a price table with a missing price counted that kind of token as free. It is refused now.
- Older figures from this script can be too low (the first three) or too high (the copied lines). Run them again.

## v0.5.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.4.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.3.1

- One placeholder in the unused tools reference reworded.

## v0.3.0

- Added `references/unused-and-list-price.md`: money wording and the unused connections check.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `token-usage-analyst-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
- Upgraded after the crew review: new workflow steps, references, a worked example and named hand-offs.
