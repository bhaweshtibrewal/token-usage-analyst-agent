"""Two periods against each other. The causes must add up to the difference, whatever the logs say."""
import contextlib
import csv
import io
import json
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/token-usage-analyst-agent"
sys.path.insert(0, str(SKILL / "scripts"))
import usage_meter as M  # noqa: E402


def ev(session, n, day, new=10, write=1000, read=50000, out=200, model="claude-opus-5-6"):
    return {"sessionId": session, "cwd": "/w", "timestamp": f"2026-09-{day:02d}T10:00:00Z", "type": "assistant", "message": {
        "id": f"{session}-{day}-{n}", "model": model, "content": [], "usage": {"input_tokens": new, "cache_creation_input_tokens": write,
            "cache_read_input_tokens": read, "output_tokens": out}}}


def run(events, *more):
    with tempfile.TemporaryDirectory() as t:
        for s in {e["sessionId"] for e in events}:
            pathlib.Path(t, s + ".jsonl").write_text("\n".join(json.dumps(e) for e in events if e["sessionId"] == s))
        o, e = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
            code = M.main(["compare", "--days", "5", "--until", "2026-09-10", "--scope", "/w", "--transcripts", t, *more])
        return code, o.getvalue(), e.getvalue()


WEEK1 = [ev("a", n, d) for d in range(1, 6) for n in range(10)]


def parts(old, new):
    prices = M.list_prices()

    def period(events):
        r = {}
        for e in events:
            x = r.setdefault(e["sessionId"], M.Run(e["sessionId"], e["sessionId"], False))
            x.records.append({"id": e["message"]["id"], "model": e["message"]["model"], "vals": list(e["message"]["usage"].values()), "w1h": 0, "effort": ""})
        return M.add_up(r.values(), prices)
    a, b = period(old), period(new)
    return M.split_change(a, b), sum(b["cost"]) - sum(a["cost"])


def test_causes_add_up_to_the_difference():
    for new in ([ev("b", n, 7, read=400000, out=5) for n in range(33)],
                [ev(s, n, 7, new=0, write=0, model="claude-fable-5-2") for s in "xyz" for n in range(3)],
                [ev("b", 1, 7, new=1234, write=0, read=0, out=0, model="claude-haiku-5-5")]):
        p, diff = parts(WEEK1, new)
        assert abs(sum(p.values()) - diff) < 1e-9, (p, diff)


def test_each_cause_is_found():
    same = [dict(e, sessionId="b") for e in WEEK1]
    cases = {"calls": [ev("b", n, 8) for n in range(150)], "sessions": [ev(f"s{k}", n, 8) for k in range(4) for n in range(50)],
             "cache_read": [ev("b", n, 8, read=400000) for n in range(50)], "output": [ev("b", n, 8, out=9000) for n in range(50)],
             "price": [ev("b", n, 8, model="claude-fable-5") for n in range(50)]}
    for want, new in cases.items():
        p, _ = parts(WEEK1, new)
        assert max(p, key=p.get) == want, (want, p)
    assert all(abs(v) < 1e-9 for v in parts(WEEK1, same)[0].values())


def test_about_the_same_one_session_and_thin():
    new = [ev("b", n, d) for d in range(6, 11) for n in range(10)]
    assert "ABOUT THE SAME" in run(WEEK1 + new)[1]
    out = run(WEEK1 + new + [ev("big", n, 8, read=400000) for n in range(60)])[1]
    assert "COST MORE" in out and "without big this period is" in out and "One session, not a habit" in out
    assert "THIN: the last period has 2 calls" in run(WEEK1 + [ev("b", n, 8) for n in range(2)])[1]


def test_a_session_over_both_periods_is_split_by_day():
    out = run([ev("a", n, d) for d in range(1, 11) for n in range(10)])[1]
    assert "2026-09-06 to 2026-09-10: 50 calls in 1 runs on 5 days" in out and "2026-09-01 to 2026-09-05: 50 calls" in out


def test_no_earlier_week_and_no_logs_are_never_ok():
    code, out, err = run([ev("a", 1, 8)])
    assert code == 2 and not out and "no priced call from 2026-09-01 to 2026-09-05" in err
    assert run([])[0] == 2 and run(WEEK1, "--since", "2026-09-01")[0] == 2 and run(WEEK1, "--days", "0")[0] == 2


def test_a_model_without_a_price_is_named():
    out = run(WEEK1 + [ev("b", n, 8) for n in range(30)] + [ev("c", 1, 8, model="other-1")])[1]
    assert "NOT IN THESE SUMS, no price: other-1 (1 calls)" in out


def test_save_adds_once_and_refuses_another_file():
    new = WEEK1 + [ev("b", n, 8) for n in range(30)]
    with tempfile.TemporaryDirectory() as t:
        p = pathlib.Path(t, "w.csv")
        assert run(new, "--save", str(p))[0] == 0 and "already" in run(new, "--save", str(p))[2]
        assert len(list(csv.reader(open(p)))) == 2
        p.write_text("my,notes\n")
        assert run(new, "--save", str(p))[0] == 2 and p.read_text() == "my,notes\n"


def test_worked_example_shows_what_the_script_prints():
    o = io.StringIO()
    with contextlib.redirect_stdout(o):
        assert M.main(["compare", "--days", "5", "--until", "2026-09-10", "--transcripts", str(ROOT / "examples/acme"), "--scope", "/work/acme"]) == 0
    assert o.getvalue().rstrip() in (SKILL / "references/worked-example.md").read_text()
