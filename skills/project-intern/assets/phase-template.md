# PHASE.md — [Project name]

> Template: replace every bracketed placeholder with project-specific approved information. Never treat an example as an approval. Retain history when updating. Redact confidential information before public commits.

## Project baseline

- Project / task name: [name]
- Tagline and short description: [text]
- Plan revision / skill version: [revision] / [version]
- Project type and starting state: [context]
- Original problem statement / authorized private reference: [safe text/reference]
- Objectives, audience, expected output and rubric: [details]
- Research sources, existing-system gaps and proposed solution: [brief with URLs/dates]
- Success criteria: [measurable or demonstrable outcome]
- Deadline (timezone), milestones and budget (currency, cap/free-only): [details]
- AI coding agent, frontend owner (external/agent/existing/none), tool, approved design: [details]
- Repository URL, visibility, branch and backup policy: [details; no tokens]
- Standing push permission (scope, revocable, approved by/date): [not granted unless confirmed]
- Deployment target, free-tier limits and authorization status: [details]

## Requirements and traceability

| Requirement ID | Source / requirement | Priority | Acceptance criterion | Phase / feature ID | Verification method |
|---|---|---|---|---|---|
| [R-001] | [requirement] | [Must/Should/Optional] | [observable criterion] | [P-01/F-001] | [test] |

Out of scope / deferred / approved N/A: [reason and approval record].

## Locked stack and architecture

| Component | Technology/version or range | Rationale / alternative | Cost / risk |
|---|---|---|---|
| [component] | [choice] | [reason] | [limits] |

- Architecture and data flow: [diagram or concise description]
- API/interface contracts, schema, auth, security controls: [details or relative project references]
- Approved folder structure: [tree]
- Dependencies/integrations and licenses: [details]
- Quality targets, test commands and environments: [details]
- Deployment / recovery strategy: [details]

## Phase roadmap

| Phase ID | Goal / feature IDs | Dependencies | Expected output | Acceptance checks | Time/cost | Status |
|---|---|---|---|---|---|---|
| P-00 | Initialize/reconcile state, repo, config | Approved baseline | Root records and lean structure | Inspect files/permissions | [estimate] | PLANNED |
| [P-01] | [feature IDs / requirements] | [phase] | [output] | [actual planned checks] | [estimate] | PLANNED |
| [P-final] | Audit, approved deployment or N/A, docs and acceptance | [dependencies] | [delivery] | [checks] | [estimate] | PLANNED |

Expand each phase with explicit tasks, file boundaries, relevant requirements, expected outcomes, verification and risks. For external frontend, include verified backend gate, prompt, user import, audit and approved integration; keep new frontend folder empty before import.

## Agent instructions and approval gates

Read this file and `COMPLETED_FEATURES.md` fully before every session and phase; inspect actual code and Git state. Do not change approved scope or begin a new phase without explicit permission. Implement in small verified features; run required tests/security/review. Update feature record only for verified behavior. Review staged and outgoing changes for confidential material, commit meaningfully and push after phase under authorized policy. No unauthorized deployment, paid action or destructive operation. Report evidence, blockers and next plan; wait for approval. Respect the installed Project Intern skill and platform instructions.

States: PLANNED → AWAITING_APPROVAL → APPROVED → IN_PROGRESS → VERIFIED → COMPLETE; BLOCKED on critical issue; NOT_APPLICABLE only with approved rationale. Backup pending is not backed up. Record remote receipt in report and reconcile at next session; never self-reference a commit's own SHA.

## Decisions, approvals and changes

| Date | Decision / phase / revision | Scope and rationale | Actual user confirmation | Status |
|---|---|---|---|---|
| [date] | [decision] | [scope] | [actual approval or pending] | [state] |

## Current state and next action

- Current phase / approved scope: [ID and revision]
- Last verified feature / phase: [ID or none]
- Pending tasks, blockers and exceptions: [details]
- Backup status / last verified receipt: [actual status]
- Next dependency-ready feature: [ID]
- Approval required next: [scope]

## Final acceptance

Map each requirement to actual feature/test evidence, review full code and both records, verify deployment if authorized, document limitations, finalize README and obtain explicit final acceptance.
