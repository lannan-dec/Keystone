# NEXT-STEPS

Rewritten at every `harness-close`. Assume the next session knows nothing that is not written here. Read this after `docs/memory/MEMORY.md` and `docs/ARCHITECTURE.md`. Plans in `docs/plans/` are dated snapshots of intent; this file is the current state. If they disagree, this file is right.

## What is true now (measured 2026-12-10)

- The harness kit v1.6.0 is installed; `python scripts/harness_lint.py` reports 0 errors and 2 third-party warnings (grill-me, ponytail frontmatter).
- No product code exists and the stack is not chosen; the CI test command is a provisional pytest default in `.github/workflows/harness-gates.yml`.
- Remote is https://github.com/lannan-dec/Keystone (public); `git ls-remote origin main` shows the head.
- Hooks are armed: `git config core.hooksPath` prints `.githooks`; both hooks must stay executable (`ls -l .githooks`).
- Branch protection on `main` (require `gates`, enforce_admins) is applied after the bootstrap commit; check with `gh api repos/lannan-dec/Keystone/branches/main/protection`.
- Cursor is the host; it has no transcript export, so `docs/sessions/raw/` stays empty for Cursor sessions.

## Step 0: re-verify before acting on anything above

1. `python scripts/harness_lint.py`
2. `git status --short && git log --oneline -3`
3. `git config core.hooksPath && ls -l .githooks`

## Open threads

- Bootstrap step 9 (prove the loop): run open, plan, a trivial change, close on a branch and merge a pull request with `gates` green; then `python scripts/harness_lint.py --ratchet --update-baseline` and commit `coverage_baseline.json`. The trivial change needs a first pytest test, or CI's Tests step stays red (pytest exits 5 with nothing collected).
- Stack decision: undecided; once chosen, update `AGENTS.md` Part B, the CI test line, the `SKIP` regex if needed, and `docs/ARCHITECTURE.md`.

## Traps, in the order they will bite

1. A non-executable hook is silently ignored by git; keep `.githooks/*` at mode 755.
2. `git stash -u` stashes the untracked `.githooks/` and disarms the gate while stashed; never stash with `-u` here.
3. Under the Cursor sandbox, `gh` and `git config` need to run outside it (the keychain and `.git/config` are blocked inside).

## Kickoff text (paste into the next session)

> Read NEXT-STEPS.md in full, then AGENTS.md, then docs/memory/MEMORY.md, then docs/ARCHITECTURE.md. Run harness-open. Then: complete bootstrap step 9 (prove the loop with one trivial change and a pull request).
