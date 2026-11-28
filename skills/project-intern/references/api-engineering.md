# API engineering

Use contract-first design before implementation. Agree on boundaries, consumers, auth, schemas and failure semantics. REST, GraphQL, RPC or library interfaces are choices, not requirements; follow the approved style and existing conventions.

- Specify operation/endpoint, method/path or function, purpose, permissions, required headers, request fields/types/constraints, response schema/status, error shape/codes, examples with synthetic values, and idempotency/rate limits where applicable. Use consistent naming and typed schemas. Consider pagination, filtering and versioning only when useful.
- Document cross-origin/session/CSRF policy, auth token or cookie behavior, timeout/retry semantics, ownership/tenant checks, and backwards compatibility. Never rely on hidden UI for authorization.
- Review contract with user/consumer before coding; changes to accepted contracts require impact analysis, approval and corresponding tests/docs. For external frontend, provide exact implemented contracts after backend verification, not speculative examples.
- Implement boundary validation and safe errors. Add contract/integration tests for success, invalid input, missing/expired auth, unauthorized resource, not found, conflict, pagination and failure where applicable. Avoid exposing internal details or secrets in logs/errors.
- Verify actual endpoints using safe environment and test data; distinguish static documentation from runtime evidence. Publish accurate API documentation (OpenAPI or equivalent where appropriate), not fabricated endpoints.

Example record: `R-012 / F-006 | POST /tasks | authenticated owner | title: nonempty string | 201 Task | 400 validation, 401 unauthenticated | test create-task`. Adapt fields to actual project.
