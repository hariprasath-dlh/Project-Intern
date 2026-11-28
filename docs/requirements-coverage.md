# Requirements coverage map

This map identifies where the agreed requirements are encoded. It is a design traceability aid, not evidence that live agents passed these behaviors. Reference filenames below are inside `skills/project-intern/references/`; templates are inside `skills/project-intern/assets/`.

| Category | Instruction / artifact | Behavior suites |
|---|---|---|
| Name, open repository, MIT, versioning, single entry + standalone planning | SKILL.md, CHATBOT_SKILL.md, LICENSE, README, CONTRIBUTING | activation, cross-agent |
| Universal project types and adaptive scope | project-discovery.md, domain-specific-workflows.md | activation, workflow |
| Existing name or unique professional name/tagline | project-discovery.md | activation, workflow |
| Complete problem analysis, simple explanation | project-discovery.md | activation |
| Deep existing-solution research, evidence, market gaps, product viability | market-research.md | workflow, activation |
| Focused requirements, final output, time, budget, commercial intent | requirements-engineering.md | workflow |
| Stack/dependencies/cost comparison, architecture/API approval | tech-stack-selection.md, system-architecture.md, api-engineering.md | workflow, approval-gate |
| Clean project structure and no unused files | coding-standards.md, system-architecture.md | workflow, frontend-ownership |
| Mandatory root PHASE.md, phases 0–final | project-state-management.md, phase-template.md | workflow, session-recovery |
| Mandatory chronological COMPLETED_FEATURES.md | project-state-management.md, completed-features-template.md | workflow, session-recovery |
| Resume by reading both files and inspecting code/Git | project-state-management.md | session-recovery |
| Four frontend ownership modes and design approval | SKILL.md, ui-ux-engineering.md | frontend-ownership |
| Backend-first external generation; completely empty folder | external-frontend-integration.md | frontend-ownership |
| Compact single-shot prompt, credit awareness, real API contracts | external-frontend-integration.md, frontend-prompt-template.md | frontend-ownership |
| Safe import, dependencies, preserve design, real integration | external-frontend-integration.md, frontend-engineering.md | frontend-ownership |
| Coding agent UI, responsive/accessibility and states | frontend-engineering.md, ui-ux-engineering.md | frontend-ownership |
| Phase approvals, scoped changes, actual verification, review | SKILL.md, implementation-planning.md, phase-review-template.md | approval-gate, failure-handling |
| Clean Code/DRY/KISS/YAGNI/SOLID, conventions and user edits | coding-standards.md, backend-engineering.md | activation, security-boundary |
| Security-by-design, auth, data integrity, input validation | security-engineering.md, database-engineering.md, api-engineering.md | security-boundary |
| TDD, risk-based checks, root cause, browser/performance evidence | testing-engineering.md, debugging.md, performance-optimization.md | failure-handling |
| User-supplied repo, meaningful commits, phase backup, scope permission | git-workflow.md | approval-gate, security-boundary, failure-handling |
| No .env/keys/confidential material, staged/outgoing scan | git-workflow.md, security-engineering.md | security-boundary |
| Final requirements-to-implementation audit | documentation-handover.md, requirements-engineering.md | workflow, failure-handling |
| Environment/CI/CD/Docker/deploy/monitoring/rollback as justified | deployment-devops.md | approval-gate, failure-handling |
| Professional README, contributions, challenges, interview/demo | documentation-handover.md | workflow |
| Chatbot planning only, no report/file creation, one transferable prompt | CHATBOT_SKILL.md, implementation-planning.md | workflow, cross-agent |
| Global installation, progressive disclosure, compatibility | SKILL.md, docs/installation.md, docs/compatibility.md | activation, cross-agent |
| Behavior boundaries, no fabricated claims, conflicts, regression evals | SKILL.md, CONTRIBUTING, tests/README.md | all suites |
| Standard handover, deadlines, budgets, traceability, definition of done | implementation-planning.md, requirements-engineering.md, testing-engineering.md | workflow, approval-gate |
| Blocked phase, version sync, reproducibility, evidence, product success | debugging.md, tools/build_chatbot.py, documentation-handover.md, market-research.md | failure-handling, cross-agent |

All 28 consolidated requirement categories and the ten additional safeguards are represented. The package intentionally adds no target-project state files at distribution time; agents create them in each target project only after the approved initialization phase. Maintainer tooling is not required at runtime. Actual model adherence and product-specific feasibility remain dependent on execution and evaluation.
