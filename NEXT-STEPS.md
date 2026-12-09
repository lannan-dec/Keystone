# NEXT-STEPS

Rewritten at every `harness-close`. Assume the next session knows nothing that is not written here. Read this after `docs/memory/MEMORY.md` and `docs/ARCHITECTURE.md`. Plans in `docs/plans/` are dated snapshots of intent; this file is the current state. If they disagree, this file is right.

## What is true now (measured 2026-12-10)

- Harness kit v1.6.0 is installed; `python scripts/harness_lint.py` reports 0 errors and 2 third-party warnings (grill-me, ponytail frontmatter).
- The only code is the placeholder `keystone/__init__.py` (`__version__`) and `tests/test_version.py`; the stack is not chosen. Local run: `uv run --with pytest --with pytest-cov pytest --cov --cov-branch --cov-report=xml` -> `1 passed`.
- `coverage_baseline.json` floors are 100.0% line and 100.0% branch (set from that one module).
- Remote https://github.com/lannan-dec/Keystone (public). `main` is protected: `gates` required, `enforce_admins` on; changes arrive by pull request (`gh api repos/lannan-dec/Keystone/branches/main/protection`).
- Hooks are armed: `git config core.hooksPath` prints `.githooks`, and both must stay executable (`ls -l .githooks`).
- Cursor is the host; it has no transcript export, so `docs/sessions/raw/` stays empty for Cursor sessions.

## Step 0: re-verify before acting on anything above

1. `python scripts/harness_lint.py`
2. `git status --short && git log --oneline -3`
3. `uv run --with pytest --with pytest-cov pytest --cov --cov-branch --cov-report=xml && python scripts/harness_lint.py --ratchet`

## Open threads

- Stack decision: undecided. When chosen, record an ADR and update `AGENTS.md` Part B, the CI test line in `.github/workflows/harness-gates.yml`, the `SKIP` regex in `scripts/prepush_check.py` if needed, `docs/ARCHITECTURE.md`, and replace or delete `keystone/`.
- Report the two kit gaps found at bootstrap upstream: hooks arrive mode 644, and `.claude/skills/` in `.gitignore` does not match a symlink.

## Traps, in the order they will bite

1. The coverage floors are 100% from a one-line module: new code must be fully covered, or the ratchet fails. Lowering a floor needs `--force` and a stated approval from the person; raise the floors again with `--ratchet --update-baseline` after real code lands.
2. A non-executable hook is silently ignored by git; keep `.githooks/*` at mode 755.
3. `git stash -u` stashes the untracked `.githooks/` and disarms the gate while stashed; never stash with `-u` here.
4. Under the Cursor sandbox, `gh` and `git config` need to run outside it (the keychain and `.git/config` are blocked inside).
5. `main` refuses direct pushes: push a branch, `gh pr create`, merge with a merge commit (keeps the trailers) when `gates` is green.

## Kickoff text (paste into the next session)

> Read NEXT-STEPS.md in full, then AGENTS.md, then docs/memory/MEMORY.md, then docs/ARCHITECTURE.md. Run harness-open. Then: ask the person what Keystone is for and which stack to use, and plan it with harness-plan.
