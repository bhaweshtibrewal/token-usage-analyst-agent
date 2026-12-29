"""Self-setup: each script runs with no .crew/ folder, and a saved key fills only a flag the user did not type."""
import contextlib
import importlib.util
import io
import os
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "skills" / "token-usage-analyst-agent" / "scripts"
CASES = {
    "usage_meter.py": (lambda tmp: ['daily', '--transcripts', tmp, '--scope', tmp], (0, 1), "context_hard_line", "--hard-limit", "400000", []),
}


def _write(tmp, name, text):
    p = pathlib.Path(tmp, name)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return str(p)


def _load(name):
    spec = importlib.util.spec_from_file_location("crew_under_test_" + name[:-3], SCRIPTS / name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _run_in(tmp, mod, argv):
    old = os.getcwd()
    os.chdir(tmp)
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            try:
                rc = mod.main(argv)
            except SystemExit as e:
                rc = e.code
    finally:
        os.chdir(old)
    return 0 if rc is None else rc


def test_scripts_run_with_no_crew_folder():
    for name, (setup, ok, _key, _flag, _val, _base) in CASES.items():
        mod = _load(name)
        with tempfile.TemporaryDirectory() as tmp:
            assert not pathlib.Path(tmp, ".crew").exists()
            rc = _run_in(tmp, mod, setup(tmp))
            assert rc in ok, (name, rc)


def test_saved_key_fills_only_a_missing_flag():
    for name, (_setup, _ok, key, flag, val, base) in CASES.items():
        mod = _load(name)
        with tempfile.TemporaryDirectory() as tmp:
            prof = _write(tmp, ".crew/profile.md", "# Project profile\n\nproject: example project\n")
            _write(tmp, ".crew/" + mod.CREW_SLUG + ".md", key + ": " + val + "\n\n## Notes\n\nignored: yes\n")
            out = mod._with_crew_profile(["--profile", prof] + base)
            assert "--profile" not in out and flag in out and out[out.index(flag) + 1] == val, (name, out)
            typed = mod._with_crew_profile(["--profile", prof] + base + [flag, "7"])
            assert typed.count(flag) == 1 and typed[-1] == "7", (name, typed)
            missing = mod._with_crew_profile(["--profile", str(pathlib.Path(tmp, "none.md"))] + base)
            assert missing == base, (name, missing)
