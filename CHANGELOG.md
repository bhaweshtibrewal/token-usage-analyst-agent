# Changelog

All notable changes to Token usage analyst are listed here. Versions follow semantic versioning.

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

## Unreleased

- Fixed `usage_meter.py daily`: a run that spans midnight is now split by day instead of counted in full on both days.
- Corrected the worked example (9 of 19 launches untagged, 47%, which changes the conclusion) and said plainly that the meter does not print the report splits.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
- Upgraded after the crew review: new workflow steps, references, a worked example and named hand-offs.
