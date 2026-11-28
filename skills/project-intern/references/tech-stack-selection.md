# Technology stack selection

Compare realistic stacks, not a fixed favorite. Respect mandatory language/framework/database restrictions and existing codebase conventions. Consider frontend, backend, database (including MySQL only when suitable), auth, API style, hosting, testing, CI, external services, tooling and relevant domain technology.

1. Identify required features, scale, latency, security, team familiarity, portability, runtime constraints, existing dependencies, budget and deadline.
2. Research official docs and supported versions, ecosystem maturity, maintenance status, security advisories, compatibility, licensing, deployment options, service quotas, cost and expected development time. Verify pricing and free tiers from current official sources; record date and assumptions. Do not promise perpetual free hosting or credits.
3. Compare two or more viable alternatives where available; explain if constraints leave only one. Use a brief matrix: stack | suitability | cost/limits | trade-offs. Avoid arbitrary numeric scores unless justified. Prefer simplest suitable architecture; do not introduce microservices, Kubernetes, queues or new databases without need.
4. Identify significant dependencies and external providers; explain alternatives, data exposure, vendor lock-in, operational impact and costs. Obtain specific approval for significant additions and paid services before use. Keep versions compatible, use lockfiles/wrappers and document upgrade strategy.
5. Recommend stack and rationale, compatibility risks, deployment options (free versus paid where relevant), backup strategy and final output. Confirm the user-selected AI coding agent and frontend ownership; distinguish external UI generation from coding-agent implementation.
6. Lock the chosen stack only after explicit approval. Record component, selected version or supported range, reason, alternatives, cost constraints and migration implications. Re-evaluate before changing the approved stack.

If research tools are missing, label unverified assumptions and ask for sources or a constrained approval. Do not invent versions, APIs, prices or package compatibility.
