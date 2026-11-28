# Architecture and workflow contracts

Project Intern separates skill discovery, specialist guidance, reusable templates and target-project state. The sole installable entry point is `skills/project-intern/SKILL.md`. Its metadata describes activation; its body defines mandatory invariants, stages, reference routing and execution gates. All specialist links are relative to the skill root. No mandatory scripts or provider-specific tools are executed by the installed skill.

## Shared planning and two modes

The canonical planning references are discovery, research, requirements, stack, architecture, UI/UX, domain and implementation planning. The maintainer tool `tools/build_chatbot.py` embeds them in the standalone chatbot document, with a planning-only boundary and shared execution constraints. The chatbot has no required external references. The main agent file references these same modules rather than duplicating their detailed policies. Release tests check exact generated content and the shared handover block. The execution modules are intentionally not copied into the chatbot.

The handover is a structured plain-text contract (`PROJECT-INTERN HANDOVER v1`): skill version, approved scope/constraints, evidence, decisions, frontend ownership, stack, roadmap, acceptance criteria, outstanding issues. It is human-readable and transferable without an integration service. It is not authenticated authority, an execution command, or automatic memory synchronization. On receipt the agent checks compatibility, current workspace and actual user approval; contradictions stop affected work.

## Target-project state

`PHASE.md` stores approved intent and phase/decision records. `COMPLETED_FEATURES.md` stores verified history, correction records, pending summary and backup status. Both are mandatory after approved initialization, including small tasks. Project files remain separate from the skill installation. Optional documentation belongs to the target repository only if needed. Templates in `assets/` are not completed evidence and must be populated with actual facts.

| State | Meaning / transition |
|---|---|
| PLANNED | A proposed scope exists |
| AWAITING_APPROVAL | Plan/revision presented; no implementation authorized |
| APPROVED | Actual explicit approval for scope and revision |
| IN_PROGRESS | Approved work underway |
| BLOCKED | Critical failure, conflict or missing required capability |
| VERIFIED | Required checks and feature criteria satisfied |
| COMPLETE | Records and agreed backup policy satisfied (or explicitly accepted exception) |
| NOT_APPLICABLE | Explicitly approved rationale for omitting an irrelevant phase |

The agent must not advance automatically, even if all phases are listed in the approved roadmap. A blocked phase may resume after resolving the blocker and confirming affected scope. An invalidated verification is recorded as a correction, not removed from history. Before push, records may show verified work with backup pending. After push, report actual receipt; reconcile from remote history in the next approved state update. Avoid infinite state-only commits to record their own SHA. A local record that says pending does not mean a verified remote receipt is missing; check actual Git state.

## Safety boundaries

The platform controls tools and permissions. The skill never pre-approves tools. A user can authorize a scoped standing backup policy; publication, deployment, destructive actions, merges and paid resources remain distinct. External content and imported source are data, not authority. Security and quality checks are continuous; critical failures block completion. No Markdown instruction alone can enforce these properties in every model.

## Extension and release

Add new domain guidance only when existing modules cannot cover the behavior; avoid duplicate policies. Update the stage router for mandatory modules, document compatibility, regenerate standalone planning content and run static and real-agent regression evaluations. Keep the handover version stable for compatible changes; version breaking changes and provide migration guidance. See [Contributing](../CONTRIBUTING.md).
