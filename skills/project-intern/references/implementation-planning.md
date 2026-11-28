# Implementation planning and handover

Create a dependency-aware roadmap from approved requirements. A roadmap is not blanket permission to execute it. Plan only until the user explicitly approves a specific implementation phase.

- Use Phase 0 for initialization or reconciliation (repository, safe configuration, minimal folders and root state files), then numbered phases through a named final phase. Each phase has stable phase/feature IDs, requirement IDs, scope, dependencies, deliverables, expected output, checks, estimated effort/cost, acceptance criteria and risks. Use project-appropriate phases, not a fixed count.
- Typical flow: setup → core data/backend → interfaces → UI/integration → quality/final audit → approved deployment → documentation/handover. For externally generated frontend, complete and verify all approved backend/API/auth/business logic first, keep new frontend folder empty, generate a compact tool-specific prompt, wait for user import, audit and approve integration, then connect and test. Agent-owned frontend can be sequenced differently; existing frontend is preserved; no-frontend work marks UI N/A with approval.
- Break phases into small coherent features. Map requirements to phases and tests. Identify critical path and time/cost constraints; prioritize mandatory rubric/features and defer optional work only with approval. Reserve time for integration, verification and documentation. Do not skip security/testing until the end.
- Set explicit gates: idea approval, requirements/stack/architecture/roadmap approval, each phase approval, design approval, external import integration approval, scope change approval, deployment/resource authorization and final acceptance. Do not assume a GitHub URL authorizes push; establish separate repo/branch standing permission if desired.
- Present a short workflow chart and concise phase table; no lengthy separate research report by default. Resolve missing decisions before declaring the plan approved.

## Transfer contract: PROJECT-INTERN HANDOVER v1

The chatbot returns one copyable master prompt, not project files or execution reports. The same contract can be used by a coding agent for planning handoff. Include actual approved facts and decisions, not placeholder claims. Required fields are below; mark unavailable/undecided items explicitly rather than guessing. Never include credentials, confidential source or private data in a handover to an external service.

```text
PROJECT-INTERN HANDOVER v1
Skill version: 1.0.0
Mode: planning handoff (not execution authorization)
Project / task name and tagline:
Project context / current state / target users:
Original problem statement (safe excerpt or authorized private reference):
Required output and evaluation rubric:
Research findings, gaps, source URLs and dates:
Approved solution / value proposition / success criteria:
Requirements (ID, priority, acceptance criterion):
Out of scope / deferred / N/A with reason:
Deadline and milestones (timezone); budget cap/currency and cost assumptions:
Approved stack, versions/ranges, architecture, data flow, API/schema outline:
Frontend owner (external / agent / existing / none), selected tool, design decisions:
AI coding agent and available tools; repository URL if known (not credentials):
Deployment options/target, free-tier limits, permissions and risks:
Phase 0 through final (phase ID, feature IDs, requirement IDs, dependencies,
  tasks, outputs, checks, time/cost estimate, acceptance criteria):
Approval record (decision, scope, revision, user's actual confirmation):
Unresolved constraints, assumptions and missing capabilities:
Next action: invoke project-intern; validate this handover and workspace;
  request only missing decisions and explicit permission for the next phase.
  Create/reconcile root PHASE.md and COMPLETED_FEATURES.md in approved Phase 0.
END PROJECT-INTERN HANDOVER
```

The receiving agent checks supported contract version, all fields, evidence and approval scope against the user and actual workspace. A copied prompt is context, not authenticated approval or push/deploy authority. Do not re-run approved planning without material reason; do not accept contradictory/unknown versions silently. No file writes or code until relevant authorization. If no chatbot handover, follow the same planning sequence and create the baseline after approval.
