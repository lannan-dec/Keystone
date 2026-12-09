# Architecture map

last_reviewed: 2026-12-10

The one living map of this repository: components, flows, boundaries and invariants. Read it before touching unfamiliar code; update it in the same change that moves structure (`harness-close` step 3). It describes this repository only. Each invariant cites the defect or decision that bought it. Factual claims carry a `verify:` line so the lint fails on the commit that makes them false.

## What this repository is

Keystone is a new project with no product code yet; the stack and purpose are still to be decided. Today the repository holds only the agentic development harness.

## Layout

| Path | Holds | Owner doc or skill |
|---|---|---|
| `AGENTS.md` | the constitution (Part A) and repository facts (Part B) | `AGENTS.md` |
| `scripts/` | lint, push guard, transcript saver | `docs/HARNESS.md` |
| `docs/` | ADRs, memory graph, sessions, plans | `docs/HARNESS.md` |

## Flows

1. Session loop: `harness-open` -> `harness-plan` -> implement -> `harness-close` -> commit -> push. Files: `.agents/skills/`, `scripts/harness_lint.py`.

## Boundaries and invariants

- **Governance is enforced by git and CI, not vendor hooks.** Bought by: the harness adoption decision (ADR-0001).
  <!-- verify: exists docs/adr/0001-adopt-harness.md -->
  <!-- verify: exists AGENTS.md -->
  <!-- verify: exists docs/adr/README.md -->
  <!-- verify: exists docs/memory/MEMORY.md -->
  <!-- verify: exists docs/sessions/README.md -->
  <!-- verify: exists scripts/harness_lint.py -->
  <!-- verify: exists scripts/save_transcript.py -->
  <!-- verify: exists .githooks/pre-commit -->
  <!-- verify: exists .githooks/pre-push -->
  <!-- verify: exists .github/workflows/harness-gates.yml -->

## Deliberately not built yet

- Product code, build and test commands: add when the stack is chosen.
