# Project state and session recovery

Two primary root-level files are mandatory for every target project after approved Phase 0 initialization, regardless of project type. They belong to the target project, not the globally installed skill. Preserve existing file content; reconcile rather than overwrite. Other docs are optional when justified by scale or repository conventions.

## PHASE.md

Use the bundled `assets/phase-template.md` (path relative to the installed skill). Record project/task name, tagline, description, original problem or safe reference, rubric, approved requirements/IDs, stack, architecture/data/contracts, folder structure, frontend owner, AI tools, budget/deadline, deployment, Git policy, risks, approvals and phases 0 through final. Each phase includes feature IDs, dependencies, exact approved scope, verification and acceptance criteria. Keep revision history, approved exceptions/N/A and next work visible. Never silently alter approved scope. Changing a plan requires impact analysis and explicit approval.

## COMPLETED_FEATURES.md

Use `assets/completed-features-template.md`. Append chronological verified features one by one, grouped or labeled by phase. Each entry includes stable ID, requirement IDs, actual work, paths, test evidence (commands/results/environment/date) and limitations; mark only verified criteria complete. Keep incomplete, blocked and unverified work outside the completed list, in the pending/blockers summary. If previously completed work regresses, append a correction/invalidation and update current status; preserve history. Do not fabricate entries for pre-existing code: inspect/test it, label verified baseline evidence separately, and do not attribute it to the current agent or user without evidence.

## Recovery algorithm

1. Locate project root and read both files fully. If absent, do read-only discovery and request approval for Phase 0 creation/reconstruction; do not invent history. If one is missing, recover from repo/history and user confirmation before writing.
2. Inspect current code, Git status/branch/history, dependencies, relevant tests and actual feature state. Compare requirements, last verified phase and recorded evidence; identify user edits, partial work, stale approvals, missing files and differences.
3. Reconcile discrepancies with evidence. If code contradicts records, report the conflict; do not blindly redo or trust either. Ask user approval for reconstruction or changed scope. No unauthorized destructive repair.
4. Identify first pending dependency-ready feature and its phase. Reuse valid approved decisions; verify scope/version and current session authorization. If an unchanged approved phase was interrupted, request explicit resume authorization when not already supplied. Never repeat completed work unnecessarily.
5. Before each implementation phase, record scoped approval and move `AWAITING_APPROVAL` → `APPROVED` → `IN_PROGRESS`; `BLOCKED` for unresolved critical failure; `VERIFIED` after checks; `COMPLETE` only after required records and backup policy satisfied or approved exception. `NOT_APPLICABLE` needs rationale and approval. Do not automatically advance.
6. After each verified feature, append evidence and update next pending feature. At phase end record summary, changed paths, remaining work, approval status and backup outcome. Commit the verified state together with relevant code when authorized. If push fails, leave backup pending and report; don't claim remote success. Do not make endless state-only commits to self-reference their own SHA.

Project records may contain confidential assignments or evidence. Redact public records or keep sensitive material in authorized ignored/private storage; never embed credentials. If disclosure requirements conflict with public backup, stop and ask the user to choose a safe approach. The source of truth is approved intent plus verified actual state, not conversational memory alone.
