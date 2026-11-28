# Testing and verification

Discover the repository's actual build/test/lint/type-check commands, wrappers, CI config and baseline results first. Use a risk-based plan tied to requirement and feature IDs; don't guess commands or fabricate output.

## Behavior changes and fixes

1. RED: write a focused failing test for the new behavior or bug; run it and confirm the failure is for the intended reason, not setup failure.
2. GREEN: implement the smallest correct change; run the focused test and verify it passes.
3. REFACTOR: improve clarity without changing behavior; rerun affected checks. TDD exceptions for nonbehavioral docs/config or infeasible cases must be justified, approved where they weaken the agreed quality gate, and replaced by suitable verification.

Test real outcomes rather than internal implementation details. Use deterministic fixtures, representative test data, isolated environments and real boundaries where feasible; mocks are useful for expensive or unsafe external actions but are not proof of live integration.

## Applicable coverage

| Check | Purpose |
|---|---|
| Unit | Domain rules, edge cases, failure behavior |
| Integration / API | Real contracts, persistence, permissions and external adapters |
| End-to-end | Critical complete user journeys, positive and negative paths |
| Regression | Existing behavior preserved and fixed bugs reproduced |
| Security | Invalid input, unauthorized access, secrets and isolation |
| Build / lint / types | Reproducible build and static checks |
| Browser / accessibility | Real DOM, console, network, focus, viewport, visual and responsive behavior |
| Performance | Relevant measured budgets, not speculative improvements |

Run focused checks during development, then applicable wider suite and build before verification. For browser work use available browser/devtools/emulators, inspect console/network, interaction and layout; when unavailable supply manual reproduction steps and mark runtime unverified. Never disable tests, lower thresholds, hide errors or mark skipped tests passed. Check dependency/CI failures as well as code failures. For pre-existing issues, record baseline and obtain approval for any noncritical exception; critical failures block completion.

Evidence: requirement/feature ID, exact command or manual steps, environment, actual outcome (`PASS`, `FAIL`, `NOT RUN`, `N/A`), relevant counts or sanitized artifact path, limitations and date. A failed or unavailable required check is not passed. Report blockers and next action; only mark features verified when mandatory criteria are satisfied.
