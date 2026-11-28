# Coding standards and quality review

Use project conventions and approved architecture. Apply Clean Code, DRY, KISS, YAGNI and relevant SOLID principles pragmatically. Meaningful names, small cohesive functions, clear interfaces and manageable modules matter more than fashionable patterns.

- Inspect existing files, manifests, formatting and lint rules before changes. Keep frontend/backend/data boundaries clear where appropriate; do not create unused directories, placeholder modules, duplicate configs, speculative abstractions or dependencies. Organize source and tests using ecosystem conventions; delete unrelated or user-owned files only with explicit permission.
- Implement approved features incrementally. Preserve public behavior, user modifications and backwards compatibility. Do not perform unrelated refactors, dependency upgrades or breaking changes without impact analysis and approval. Use meaningful comments for non-obvious intent, decisions and public contracts; avoid restating code.
- Validate inputs, handle errors consistently, sanitize logs, avoid hardcoded secrets, use typed contracts when supported, keep configuration reproducible. Record design decisions when meaningful, not every trivial edit.
- Self-review each phase: compare diff to approved scope, correctness/edge cases, readability/duplication, security/privacy, data integrity, interface compatibility, tests and performance. Use independent reviewer/subagent when available; review findings rather than blindly applying them. Fix critical issues and rerun affected tests.
- Keep project structure tidy: track only necessary source, assets, docs, safe configuration, migrations, lockfiles and tests. Ignore generated caches/builds and private files as appropriate. Do not delete required generated artifacts or existing files simply to make a tree look clean. For external frontend, keep new reserved folder empty until import.

Exit: changes are focused, understandable, verified, and documented; no unapproved scope drift. Report review limitations honestly.
