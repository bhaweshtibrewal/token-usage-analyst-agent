"""report: the week against the last, the dearest session taken apart and one change, on one small page."""
import contextlib
import io
import json
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/token-usage-analyst-agent/scripts"))
import usage_meter as M  # noqa: E402


def ev(session, n, day, clock="10:00", read=50000, out=200):
    return {"sessionId": session, "cwd": "/w", "timestamp": f"2026-09-{day:02d}T{clock}:00Z", "type": "assistant", "message": {
        "id": f"{session}-{day}-{n}", "model": "claude-opus-5-6", "content": [{"type": "text", "text": "SECRET WORDS"}],
        "usage": {"input_tokens": 10, "cache_creation_input_tokens": 1000, "cache_read_input_tokens": read, "output_tokens": out}}}


def run(events, *more):
    with tempfile.TemporaryDirectory() as t:
        for s in {e["sessionId"] for e in events}:
            pathlib.Path(t, s + ".jsonl").write_text("\n".join(json.dumps(e) for e in events if e["sessionId"] == s))
        o, e = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
            code = M.main(["report", "--days", "5", "--until", "2026-09-10", "--scope", "/w", "--transcripts", t, *more])
        return code, o.getvalue(), e.getvalue()


OLD = [ev("a", n, d) for d in range(1, 6) for n in range(10)]
BIG = [ev("b", n, 7, f"{10 + n // 6}:{n % 6}0", read=20000 * n) for n in range(36)]


def test_one_page_with_the_session_taken_apart():
    code, out, err = run(OLD + BIG + [ev("c", n, 8) for n in range(3)])
    assert code == 0 and out.startswith("COST MORE"), out + err
    assert "THE DEAREST SESSION, b:" in out and "SECRET" not in out, out
    assert "passed 200,000 tokens at 2026-09-07" in out and " 11:40. " in out and "15:50" in out, out
    assert out.count("CHANGE:") == 1 and "clear and go on from the file" in out, out
    assert len([x for x in out.splitlines() if x.strip()]) <= 14, out


def test_the_shown_slots_and_the_share_add_up():
    runs = {}
    for e in BIG:
        r = runs.setdefault("b", M.Run("b", "b", False))
        r.records.append({"id": e["message"]["id"], "model": e["message"]["model"], "vals": list(e["message"]["usage"].values()), "w1h": 0, "effort": "", "at": e["timestamp"][:16]})
    slots, late, passed = M.take_apart(list(runs.values()), "b", M.list_prices(), 200_000)
    total = sum(M.add_up([r for r in runs.values()], M.list_prices())["cost"])
    assert abs(sum(s["cost"] for s in slots.values()) - total) < 1e-9 and 0 < late < total and passed == "2026-09-07T11:40"


def test_a_quiet_week_and_no_week_before():
    code, out, _ = run(OLD + [ev("b", n, d) for d in range(6, 11) for n in range(10)])
    assert code == 0 and "ABOUT THE SAME" in out and "CHANGE: none needed" in out, out
    code, out, err = run(BIG)
    assert code == 2 and "nothing to compare" in err and not out, out
    assert run(OLD + BIG, "--since", "2026-09-01")[0] == 2


def test_json():
    code, out, _ = run(OLD + BIG, "--json")
    assert code == 0 and json.loads(out)["mode"] == "report" and json.loads(out)["rows"]
