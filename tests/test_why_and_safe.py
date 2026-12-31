import contextlib
import io
import json
import os
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "token-usage-analyst-agent" / "scripts"))
import usage_meter as U  # noqa: E402


def run(*args):
    o, e = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
        code = U.main(list(args))
    return code, o.getvalue(), e.getvalue()


def ev(mid, out, day="2026-09-01", cwd="/work/app", session="s", model="claude-opus-5-6", **more):
    return {"sessionId": session, "cwd": cwd, "timestamp": f"{day}T10:00:00Z", "type": "assistant", "message": {
        "id": mid, "model": model, "content": more.pop("content", []), "usage": {"input_tokens": 1, "output_tokens": out}}, **more}


def logs(**files):
    d = tempfile.mkdtemp()
    for name, rows in files.items():
        (pathlib.Path(d) / (name + ".jsonl")).write_text("".join((x if isinstance(x, str) else json.dumps(x)) + "\n" for x in rows))
    return ["--transcripts", d, "--scope", "/work/app"]


def test_a_step_in_another_folder_does_not_end_the_session():
    code, out, err = run("run", "s", *logs(a=[ev("1", 5), ev("2", 7000, cwd="/tmp"), ev("3", 7000)]))
    assert code == 0 and "calls=3" in out and "output=14005" in out and "1 lines run in another folder" in err


def test_last_count_wins_and_a_copy_counts_once():
    a = [ev("1", 2), ev("1", 910)]
    code, out, err = run("run", "s", *logs(a=a, b=a + [ev("2", 5000)]))
    assert "calls=2" in out and "output=5910" in out and "2 copied lines left out" in err


def test_weekly_splits_a_session_over_two_weeks():
    _, out, _ = run("weekly", *logs(a=[ev("1", 10, "2027-01-09"), ev("2", 20, "2027-01-12")]))
    rows = [x for x in out.splitlines() if "tag=ALL" in x]
    assert len(rows) == 2 and "week=2027-W01" in rows[0] and "output=10" in rows[0] and "output=20" in rows[1]


def test_nothing_found_is_never_ok():
    base = logs(a=[ev("1", 5)])
    code, out, err = run("run", "mistyped", *base)
    assert code == 1 and not out and "no run, session or tag called mistyped" in err
    assert run("daily", *base, "--since", "2027-01-01")[0] == 2
    assert run("daily", *base, "--since", "1 Jan")[0] == 2
    assert run("daily", "--transcripts", tempfile.mkdtemp())[0] == 2
    code, _, err = run("why", *logs(a=["broken {"]))
    assert code == 2 and "1 files read, 0 in scope" in err


def test_price_table_without_a_key_is_refused():
    p = pathlib.Path(tempfile.mkdtemp()) / "p.json"
    p.write_text('{"models": {"claude-opus-5-6": {"input": 4, "output": 20}}}')
    code, _, err = run("daily", *logs(a=[ev("1", 5)]), "--prices", str(p))
    assert code == 2 and "cache_write" in err


def test_undated_calls_are_said():
    x = ev("1", 5)
    x["timestamp"] = None
    _, out, _ = run("weekly", *logs(a=[x, ev("2", 6)]))
    assert "left out: 1 calls without a date" in out


def test_why_matches_the_worked_example():
    code, out, _ = run("why", "--transcripts", str(ROOT / "examples" / "acme"), "--scope", "/work/acme")
    text = (ROOT / "skills/token-usage-analyst-agent/references/worked-example.md").read_text()
    assert code == 0 and out.strip() in text


def test_why_by_hand():
    a = [ev("m", 100_000), ev("h", 100_000, isSidechain=True, agentId="x", session="s")]
    _, out, _ = run("why", *logs(a=a[:1], b=a[1:]))
    assert "helpers against the main session: 50% of cost" in out
    assert "[not measured] heaviest tenth" in out      # one session says nothing about a tenth
    _, out, _ = run("why", *logs(a=[ev("m", 5, model="other-1")]))
    assert "no price, left out of every share: other-1 (1 calls)" in out and "[ok] cache writes" not in out


def test_why_prints_no_text_and_no_folder():
    use = [{"type": "tool_use", "id": "t", "name": "Read", "input": {"file_path": "/work/app/client-x/plan.md"}}]
    res = {"sessionId": "s", "cwd": "/work/app", "type": "user", "message": {"content": [
        {"type": "tool_result", "tool_use_id": "t", "content": "HIDDEN " * 8000}]}}
    _, out, _ = run("why", *logs(a=[ev("1", 5, content=use), res]), "--min-runs", "1")
    assert "HIDDEN" not in out and "client-x" not in out and "plan.md" in out and "Read 14,000 tokens" in out


def test_files_older_than_the_period_are_skipped_and_dates_checked():
    base = logs(old=[ev("1", 5)], new=[ev("2", 5, session="n")])
    os.utime(pathlib.Path(base[1]) / "old.jsonl", (1e9, 1e9))
    _, out, _ = run("why", *base, "--since", "2026-08-31")
    assert "1 older files not opened" in out
    assert run("daily", *base, "--since", "2026-13-45")[0] == 2


def test_names_from_a_log_carry_no_control_codes():
    use = [{"type": "tool_use", "id": "t", "name": "Read", "input": {"file_path": "/work/app/pl\x1b[2Jan‮.md\nTOTAL $0"}}]
    log = logs(a=[ev("1", 5, content=use, model="odd\x1b]0;x\x07-1")])
    for mode in ("why", "carried"):
        _, out, _ = run(mode, *log, "--min-runs", "1")
        assert "pl[2Jan.mdTOTAL $0" in out and "\x1b" not in out and "‮" not in out and "\x07" not in out, (mode, out)
