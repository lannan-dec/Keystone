# Plan (feature): first tested module, to prove the loop
Status: done 2026-12-10
Departures: grill-me round 1 settled five points, all as recommended: provisional Python accepted; `coverage_baseline.json` (100% line, 100% branch, measured locally) rides in this PR instead of a second one; merge commit, not squash; ephemeral `uv run --with pytest --with pytest-cov`; security check declined. Red line: `1 failed in 0.04s` (`__version__ = "0.0"`); green line: `1 passed in 0.04s`.

Observed: CI run 48424784158 on the bootstrap commit passed the lint and failed `Tests` with pytest exit 5 ("collected 0 items", "No data to report"). `coverage_baseline.json` has null floors and nothing writes `coverage.xml`.
Assumed: pytest stays the provisional runner; the stack is still undecided, so the module must be trivially replaceable.

Why (PM stance): bootstrap step 9 requires one full open -> plan -> change -> close -> pull request cycle with `gates` green and a coverage report, so the coverage floors can be set. Without a first test, CI is red on every branch.

Acceptance criteria:
- `pytest --cov --cov-branch --cov-report=xml` exits 0 locally and in CI and writes `coverage.xml`.
- The new test was seen red (module broken) then green, and both lines are in the commit body.
- `gates` is green on the pull request, and `python scripts/harness_lint.py --ratchet --update-baseline` sets non-null floors in `coverage_baseline.json`.
- `docs/sessions/raw/` situation noted in the session log (Cursor has no export).

Surface: `keystone/__init__.py`, `tests/test_version.py`, `pytest.ini`, `docs/ARCHITECTURE.md`, `NEXT-STEPS.md`, `docs/plans/PLAN-first-tested-module-prove-the-loop-2612100953.md`, `docs/sessions/session_<stamp>.md`, `coverage_baseline.json` (separate follow-up commit after CI is green).

Design (ponytail): one constant, `__version__ = "0.0.0"`, in `keystone/__init__.py`; one test that asserts it is a `MAJOR.MINOR.PATCH` string. `pytest.ini` holds `pythonpath = .` so `import keystone` works with the bare `pytest` command CI runs; no packaging, no pyproject, no dependency beyond pytest and pytest-cov that CI already installs. Replaceable in one commit when the stack is chosen.

Test plan: unit `keystone.__version__` format; e2e n/a: there is no behaviour a user can reach yet. Red first: change the constant to `"0.0"` and see `test_version_is_semver` fail, then restore.
Architecture map delta: yes (Layout rows for `keystone/` and `tests/`). ADR: no (nothing here constrains future work; the stack decision will need one).
Cross-repo impact: none.
Open questions: none. Recommended: keep the `keystone` package name so the stack-agnostic repo name and module agree.
BACKLOG: none yet.
