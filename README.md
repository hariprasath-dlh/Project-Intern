# Project Intern

**A portable, approval-driven engineering workflow for AI-assisted software development.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Version: 1.0.0](https://img.shields.io/badge/version-1.0.0-informational.svg)](CHANGELOG.md) [![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-555.svg)](https://agentskills.io/)

Project Intern helps developers turn a problem statement into a researched, planned, implemented and verified software project. It provides a reusable set of engineering instructions for coding agents, with a standalone planning companion for chatbots. It is designed to keep the developer in control of scope, technical decisions, costs, repository changes and delivery.

It works across different technology stacks and project sizes: technical assignments, hackathons, greenfield applications, existing repositories, AI/ML projects, feature updates and maintenance. The workflow adapts to the project instead of imposing a particular framework or unnecessarily complex architecture.

> Project Intern is an instruction package, not a new AI model, a hosted service, an autonomous deployment tool or an enforcement sandbox. Actual behavior depends on the client, model, available tools and permissions. Review every consequential change.

## Why Project Intern?

Coding agents can start implementation before requirements are understood, lose decisions between sessions, invent integration contracts, or report completion without verification. Project Intern addresses those failure modes through a structured lifecycle:

| Problem | Project Intern approach |
|---|---|
| Unclear problem statements | Plain-language analysis, existing-system research and approved solution proposal |
| Scope drift and unnecessary complexity | Locked requirements, proportionate architecture and explicit phase gates |
| Lost context between sessions | Two root-level project records and codebase reconciliation |
| Disconnected generated frontend | Backend-first external generation and contract-driven integration |
| Unverified progress | Requirement-to-feature traceability and actual test evidence |
| Unsafe repository changes | Scoped Git permissions, meaningful commits and pre-push secret checks |
| Weak project handover | Final audit, reproducible setup and evidence-based documentation |

## Two ways to use it

| | Chatbot planning companion | Coding agent skill |
|---|---|---|
| Entry point | [`CHATBOT_SKILL.md`](CHATBOT_SKILL.md) | [`skills/project-intern/SKILL.md`](skills/project-intern/SKILL.md) |
| Best for | Research, product decisions and planning | Implementation, integration, testing and delivery |
| Setup | Attach or paste the standalone file | Install the entire skill directory |
| Output | One approved project handover prompt | Verified changes, state files and delivery artifacts |
| Tools | Chat and optional research | Workspace access and appropriate execution tools |

The chatbot is optional. The coding agent can perform the entire lifecycle independently. Both modes share planning policies and a versioned handover contract; they do not share automatic memory or grant each other permissions.

## Quick start

### 1. Install the coding agent skill

After this repository is published, install the skill globally using the third-party [skills CLI](https://www.skills.sh/docs/cli) (requires Node.js/npm and a compatible client):

```bash
npx skills add hariprasath-dlh/Project-Intern --skill project-intern --global
```

Review the source and installer prompts before confirming. Select only the agents you want to configure. The package itself needs no runtime dependencies or API keys. For manual installation, copy the entire `skills/project-intern/` directory to your client's documented user-level skills location; copying only `SKILL.md` will omit mandatory references.

See [Installation](docs/installation.md) for paths, local/remote differences, update guidance and troubleshooting. See [Compatibility](docs/compatibility.md) for documentation-backed support and test status.

### 2. Start a project directly in your coding agent

Open the target project workspace. Invoke `project-intern` using the client's supported skill command or selection interface. For example, Codex supports `$project-intern`; Claude Code supports `/project-intern` when the skill is discovered. Then supply your task:

```text
Use project-intern for this project.
Problem statement: Build a campus equipment booking system.
Deadline: 3 days. Budget: zero cost.
Frontend: Lovable. Coding agent: Codex.
I will provide the target GitHub repository URL.
Analyze the task first. Do not implement until I approve the plan and phase.
```

The agent should explain the problem, research existing solutions, collect missing decisions, and present a practical roadmap before modifying project files.

### 3. Alternatively, plan with a chatbot first

Download or open [`CHATBOT_SKILL.md`](CHATBOT_SKILL.md) and attach it to ChatGPT, Claude, Gemini, Grok or another chatbot that can read Markdown. If attachments are unavailable, paste its contents. Provide the problem statement, budget, deadline, preferred coding agent and frontend tool. Ask it to follow the attached planning instructions.

Review the proposed solution, requirements, stack and roadmap. Once approved, copy its **PROJECT-INTERN HANDOVER v1** master prompt into your coding agent's chat, invoke the installed skill and authorize Phase 0. The agent validates the handover against the workspace and asks only for material missing decisions. A handover is not permission to execute, push or deploy.

### 4. Resume an existing project

```text
Use project-intern. Resume this project from the next pending approved feature.
Read PHASE.md and COMPLETED_FEATURES.md, inspect the actual code and Git status,
then present the next phase plan. Do not repeat verified work or change scope.
```

If the records do not exist, the agent audits the repository and proposes an approved reconciliation phase instead of inventing a development history.

## Engineering lifecycle

```mermaid
flowchart TD
    A[Problem and naming] --> B[Research existing systems and gaps]
    B --> C[Approve proposed solution]
    C --> D[Requirements, budget, stack and roadmap]
    D --> E{Approve baseline and Phase 0}
    E -->|Approved| F[Initialize or reconcile project state]
    F --> G{Approve next phase}
    G -->|Approved| H[Implement scoped features]
    H --> I[Verify and review]
    I -->|Critical failure| J[Block and resolve]
    J --> I
    I -->|Verified| K[Update records, commit and authorized backup]
    K --> L{All phases ready?}
    L -->|No| G
    L -->|Yes| M[Final requirement audit]
    M --> N[Authorized deployment or approved N/A]
    N --> O[Documentation and final acceptance]
```

Every implementation phase follows a predictable cycle: plan → user approval → implement → test/review → record verified features → meaningful commit → authorized backup → report → stop for next approval. Missing permissions or required checks must be reported, not bypassed. For small tasks, the phase count and documentation depth are reduced; the safety and evidence rules remain.

## Persistent project state

The installed skill is reusable; project-specific state belongs to the target repository. After plan approval and Phase 0 authorization, the agent creates or reconciles these two primary files at its root:

| File | Purpose |
|---|---|
| `PHASE.md` | Approved requirements, stack, architecture, constraints, phase roadmap, decisions, approvals and acceptance criteria |
| `COMPLETED_FEATURES.md` | Chronological record of verified features, test evidence, corrections, blockers and backup status |

These records are read before each development session and phase, alongside the actual code and Git state. They are not substitutes for verification. Additional documentation is created only when useful. Never commit confidential task material or secrets to public repositories.

A typical separate frontend/backend project might use:

```text
my-project/
├── PHASE.md
├── COMPLETED_FEATURES.md
├── README.md
├── .gitignore
├── frontend/
├── backend/
└── database/             # Only if separate migrations/schema are justified
```

This is illustrative, not a mandatory framework layout. Existing conventions take priority when compatible with the approved plan.

## External frontend workflow

When the user selects Lovable, Bolt, v0 or another frontend generator, Project Intern follows a strict backend-first path:

1. Lock the project scope, architecture, ownership and UI brief.
2. Complete and verify the approved backend, database, authentication and API contracts. Keep the designated new `frontend/` directory completely empty until import.
3. Inspect real backend behavior and produce one concise, tool-specific frontend master prompt. Optimize for the available credit budget without guaranteeing external pricing or generation outcomes.
4. Wait for the user to generate/export the UI and import the files.
5. Audit the imported files, dependencies, security and contract compatibility; obtain integration approval.
6. Connect actual backend functionality, preserve the approved design and verify end-to-end behavior.

Agent-owned frontend, existing frontend and projects without UI use their own approved paths. The skill does not automatically contact external AI tools or spend credits.

## Engineering and safety policies

Project Intern requires explicit approval for each phase, significant scope changes, destructive operations, publication, merging, live deployments and paid services. The user supplies the target repository; ordinary phase-end backup pushes can be authorized by a standing, revocable policy for a specific remote and branch. The skill requires staged/outgoing secret checks, meaningful commits and honest backup status. `.env` files, API credentials and confidential content must not be published.

Verification includes applicable TDD, integration and regression tests, security review, real browser checks where available, and evidence-based performance work. Critical failures block completion. Missing tools or unrun tests must be reported; no fabricated success is permitted.

## Repository layout

```text
Project-Intern/
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CHATBOT_SKILL.md
├── skills/
│   └── project-intern/
│       ├── SKILL.md           # One discoverable agent entry point
│       ├── references/        # Phase-specific engineering policies
│       └── assets/            # Reusable project-state and prompt templates
├── docs/                      # Installation, examples, architecture, evidence
├── tests/                     # Static checks and behavioral evaluation scenarios
└── tools/                     # Maintainer-only chatbot synchronization utility
```

The entry point loads relevant references on demand. The standalone chatbot file embeds shared planning guidance, generated from the canonical references so updates can be checked for consistency. See [Architecture](docs/architecture.md).

## Validation and limitations

Maintainers can run the local package checks with Python 3.9+; no third-party packages are required for the included checks:

```bash
python tools/build_chatbot.py --check
python -m unittest discover -s tests -p 'test_*.py'
```

The tests check the package, references, synchronization and key textual boundaries. The scenario suites in [`tests/`](tests/) specify real-agent behavior to evaluate separately. Static checks do not prove the model will obey every instruction. See [Validation report](docs/validation-report.md) and [Compatibility](docs/compatibility.md) for what was actually checked and what remains untested.

## Documentation

- [Installation and updates](docs/installation.md)
- [Usage examples and handover](docs/usage-examples.md)
- [Architecture and state model](docs/architecture.md)
- [Compatibility and limitations](docs/compatibility.md)
- [Official sources and design rationale](docs/sources.md)
- [Requirements coverage](docs/requirements-coverage.md)
- [Contributing and release policy](CONTRIBUTING.md)

## License and attribution

Released under the [MIT License](LICENSE). The project is maintained at [hariprasath-dlh/Project-Intern](https://github.com/hariprasath-dlh/Project-Intern). It is an independent project using the open Agent Skills format; it is not affiliated with or endorsed by the named AI providers or frontend tools. Their services, terms, availability and prices are separate from this package.
