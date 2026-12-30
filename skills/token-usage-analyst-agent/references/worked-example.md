# Worked examples (invented)

## A founder's ten days

Acme Forms, one founder, Claude Code on Opus 5.6, ten sessions in ten days and four small helpers on Sonnet 5.6. The invented logs
are in `examples/acme` of the repository.

```text
$ python3 scripts/usage_meter.py why --transcripts examples/acme --scope /work/acme
[ok] helpers against the main session: 2% of cost
    threshold 50%
[ok] heaviest tenth of the sessions: 49% of cost in 1 of 10 (day07-ac)
    threshold 50%, from 10 sessions
[LOOK] cache writes: 60% of cost
    threshold 40%
    do: look for a break, a model switch or many short sessions with a large start; clear or hand over before a break
[LOOK] starting load of a session (median): 38,010 tokens
    threshold 30,000
    do: list what loads before you type with /context, then move or switch off the largest
[LOOK] calls above 200,000 tokens of context: 15% of 240 calls
    threshold 10%
    do: save state in a file at that line, clear and go on from the file
[ok] largest tool results: Bash 4,000 tokens, 0 over 10,000
    threshold 10,000 tokens each
[LOOK] files read by 3 or more runs: spec.md 5 runs
    threshold none
    do: one page of facts with line numbers, or tell the agent which part to open
[ok] calls at the top effort levels: 0%
    threshold 30%
read: 14 files, 14 in scope, 0 from another folder
```

What the agent answers:

1. Biggest: writing the cache is 60% of the cost, over the 40% line.
2. Two reasons in the logs. Every session starts at 38,010 tokens, so ten starts write 380,000. And day 7 had a break of 80
   minutes at 218,000 tokens, after which all of it was written again.
3. First change: see what loads before the first prompt (`/context`) and move the largest part out. That helps every session.
4. Same command again in two weeks. The starting load should be under 30,000.

What it does not say: that the five reads of `spec.md` were wrong. It says five runs looked something up there, so one page of
facts may be cheaper.

## A small team's week

Company A runs a small agent team on one repo at /work/app. Tags look like `[export-feature]`. The team sets a hard
context limit of 400,000 tokens. Everything below is invented.

### Setup

- Field names checked on five lines: they match the defaults. No field map needed.
- Cross-check: three runs. Meter peaks 182,400, 96,100 and 311,900. The tool reported the same three. Match.

### The weekly run

```text
$ python3 S/usage_meter.py weekly --transcripts logs --scope /work/app --hard-limit 400000 --prices prices.json
week=2027-W09  tag=ALL  runs=41  calls=1,930  peak=432,000  fresh_input=1,204,000  cache_write=3,880,000  cache_read=61,200,000  output=902,000  past_limit=1  ...
week=2027-W09  tag=export-feature  runs=6  calls=410  peak=432,000  ...
week=2027-W09  tag=untagged  runs=9  calls=260  peak=120,500  ...
launches  export-feature=6  invoice-fix=4  untagged=9
```

(Thousands separators added here for reading. The meter prints plain digits.)

### What the report says

- 9 of 19 launches were untagged (47%, from the `launches` line: 6 + 4 + 9). Over a third, so this goes first and the
  tag tables mean little until the share falls.
- One run passed the 400,000 limit: the export feature's fourth run.
- Cache reads are about 50 times fresh input. Cache hits are doing most of the work.
- `carried` showed one 40 KB design file read whole by 14 runs. Sent to the context engineer to split.
- Cost view: priced per kind from a table read on 1 March. Cache reads were the largest line.

### Ledger

41 rows appended to usage-ledger.csv before the old transcripts were cleaned up.
