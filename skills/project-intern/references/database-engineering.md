# Database engineering

Select persistence from requirements, not default preference: compare relational (e.g. MySQL/PostgreSQL), document, local/embedded or other suitable stores. Consider relationships, query access patterns, transactions, consistency, scale, hosting cost, backups, privacy and maintenance. Obtain approval before switching stores.

- Define schema/data dictionary, primary/foreign keys, uniqueness, nullability, types, defaults, ownership/tenant boundaries and constraints. Design indexes based on queries and measured needs; use pagination and avoid N+1 patterns.
- Use versioned migrations, reproducible setup, synthetic seed data and separate test/dev/prod access. Do not commit live databases, customer data or confidential dumps. Use least-privilege roles and secure connection configuration.
- Validate data at boundaries and enforce invariants at storage level. Use parameterized queries/ORM safely, transactions and concurrency controls. Consider deletion/retention policy and auditability where needed.
- For existing schema changes, inspect actual schema and migration state, test migrations on safe data, assess compatibility, locking, data loss and rollback. Require explicit approval for destructive production changes, backups and recovery plan; never run them by assumption.
- Verify fresh setup, forward migrations, data integrity, typical/edge query behavior, rollback or forward recovery where applicable, and performance with representative safe data. Record exact commands and results.

Deliver schema/relationships, migration plan, access and backup policy, test evidence, and known limitations. No live credential or confidential data in state/docs.
