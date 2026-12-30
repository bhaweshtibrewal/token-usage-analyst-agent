import contextlib
import io
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "token-usage-analyst-agent" / "scripts"))
import usage_meter as U  # noqa: E402

FIX = ROOT / "tests" / "fixtures"
BASE = ["--transcripts", str(FIX), "--scope", "/work/app"]


def run(args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = U.main(args)
    return code, buf.getvalue()


def rows(args):
    code, out = run(args + ["--json"])
    assert code == 0
    return json.loads(out)["rows"]


def test_no_text_field_in_any_output():
    team = ["--hard-limit", "400000", "--suite-pattern", r"npm test", "--message-tool", "SendMessage",
            "--prices", str(FIX / "prices-example.json")]
    for mode in (["daily"], ["weekly"], ["carried", "--min-runs", "2"], ["run", "export-feature"], ["run", "s1"]):
        for extra in ([], ["--json"]):
            code, out = run(mode + BASE + team + extra)
            assert code == 0
            assert "SECRET-TEXT-MARKER" not in out
            assert "duplicate line" not in out and "please build" not in out


def test_out_of_scope_session_is_skipped():
    _, out = run(["daily"] + BASE)
    assert "999999" not in out


def test_duplicate_lines_count_once_and_types_stay_separate():
    r = rows(["run", "s1"] + BASE)[0]
    assert "fresh_input=121" in r      # 100 + 10 + 5 + 5 + 1, the duplicate line not counted again
    assert "cache_write=1002" in r and "cache_read=501113" in r and "output=88" in r
    assert "calls=5" in r


def test_tag_regex_links_launch_to_run_and_untagged_default():
    r = rows(["run", "export-feature"] + BASE)[0]
    assert "runs=1" in r and "peak=500005" in r
    wk = rows(["weekly"] + BASE)
    launches = [x for x in wk if x[0] == "launches"][0]
    assert "export-feature=1" in launches and "untagged=1" in launches
    custom = rows(["weekly"] + BASE + ["--tag-regex", r"^(no) tag"])
    assert "no=1" in [x for x in custom if x[0] == "launches"][0]


def test_team_rules_are_opt_in_flags():
    plain = rows(["daily"] + BASE)
    assert not any(c.startswith(("past_limit", "suite_runs", "messages")) for r in plain for c in r)
    team = rows(["daily"] + BASE + ["--hard-limit", "400000", "--suite-pattern", "npm test", "--message-tool",
                                    "SendMessage"])
    day1 = [r for r in team if r[0] == "day=2027-03-01"][0]
    assert "past_limit=1" in day1 and "suite_runs=2" in day1


def test_carried_and_cost_view():
    assert rows(["carried", "--min-runs", "2"] + BASE) == [["runs=2", "file=/work/app/README.md"]]
    r = rows(["run", "s1"] + BASE + ["--prices", str(FIX / "prices-example.json")])[0]
    assert any(c.startswith("cost_cache_read=") for c in r) and "prices_read=2027-03-01" in r
    assert not any(c.startswith("cost_total") for c in r)


def test_bad_input():
    assert run(["run"] + BASE)[0] == 2
    assert run(["daily", "--transcripts", "/no/such", "--scope", "/x"])[0] == 2


def test_lines_without_message_ids_each_count_once():
    r = rows(["run", "s3", "--transcripts", str(FIX), "--scope", "/work/noid"])[0]
    assert "calls=3" in r and "fresh_input=3" in r


def test_daily_splits_a_run_that_spans_two_days(tmp_path=None):
    import tempfile
    def ev(mid, day, out):
        return json.dumps({"sessionId": "sx", "cwd": "/work/app", "timestamp": f"2027-03-{day}T10:00:00Z",
                           "type": "assistant", "message": {"id": mid, "model": "model-a", "content": [],
                           "usage": {"input_tokens": 1, "cache_creation_input_tokens": 0,
                                     "cache_read_input_tokens": 0, "output_tokens": out}}})
    with tempfile.TemporaryDirectory() as d:
        (pathlib.Path(d) / "x.jsonl").write_text("\n".join([ev("a", "01", 10), ev("b", "02", 20)]) + "\n")
        r = rows(["daily", "--transcripts", d, "--scope", "/work/app"])
    assert "day=2027-03-01" in r[0] and "output=10" in r[0] and "calls=1" in r[0]
    assert "day=2027-03-02" in r[1] and "output=20" in r[1] and "calls=1" in r[1]
