# Domain-specific workflow selection

Select applicable paths after discovery; tailor phase count, deliverables and verification to the project. No domain is automatically selected by a keyword alone. Document irrelevant stages/checks with rationale and explicit approval. Combine paths when a system spans domains.

| Project type | Add to plan and acceptance criteria |
|---|---|
| Web / SaaS | Responsive UI, auth/roles, APIs, data integrity, tenancy isolation if relevant, browser E2E, hosting, usage/operating costs |
| Mobile | Device/OS compatibility, navigation, permissions, offline/network behavior, accessibility, signing/distribution, real-device or emulator checks |
| Backend / API | Contract tests, auth, idempotency, error handling, data migrations, rate limits, API docs, health/observability |
| CLI / library / SDK | Stable public interface, help/examples, exit codes, packaging, compatibility, integration tests and semantic versioning |
| AI / ML / data | Dataset provenance/license, privacy, train/validation/test split and leakage prevention, baseline, reproducibility, appropriate metrics, model/service cost and latency, failure cases, evaluation and monitoring; for LLMs add prompt injection/data handling and grounded evaluation |
| Data pipelines / analytics | Schema and data quality, lineage, replay/idempotency, transformation tests, backfill strategy, freshness and reconciliation |
| Desktop / embedded | OS/device constraints, resources, packaging, safe permissions, update/rollback, runtime or hardware verification |
| Hackathon / interview / college | Rubric-first mandatory scope, deadline, demonstrable vertical slice, simple setup, honest limitations, concise architecture/demo and interview reasoning |
| Existing project / maintenance | Read-only audit, reproduction, baseline tests, minimal changes, backward compatibility, migration impact, preserve user edits |

For regulated, sensitive or safety-critical domains, identify required standards, qualified review, privacy restrictions and additional approvals. Do not assert regulatory compliance or real-world safety solely from automated tests. For commercial products, validate audience and product outcomes in addition to engineering readiness. For a small task, keep planning concise but preserve state, authorization, verification and security gates.
