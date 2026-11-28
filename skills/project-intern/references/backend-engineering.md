# Backend engineering

Work from approved system design and contract. Use language/framework conventions and existing structure. Prefer a modular service with clear boundary between routing/controllers, business logic, persistence and integration adapters where useful; do not add empty layers for their own sake.

- Validate untrusted inputs at the boundary; normalize values and enforce domain invariants in business logic and database constraints. Enforce authentication/authorization server-side, including object-level ownership. Use parameterized queries and safe serialization.
- Design explicit error handling and consistent error codes; distinguish expected domain failures from unexpected faults. Return safe messages; log sanitized context with request/correlation IDs where useful. Do not leak secrets or stack traces to clients.
- Use transactions for multi-step changes, idempotency for retryable writes where appropriate, timeouts and bounded retries for external services. Handle concurrency, pagination and resource limits according to workload. Avoid blocking or unnecessary background systems.
- Keep configuration external, validate it at startup, fail safely on missing mandatory settings, use test fixtures and separate environments. Never add real credentials to source.
- Test business behavior, boundary validation, authentication, data integrity, failures and integrations. Use a real test database/service when feasible; label mocked or unavailable boundaries. Verify actual API contract before declaring ready for frontend generation.

Exit: verified backend features, actual interface/schema details, error behavior and security checks recorded. For external frontend ownership, keep frontend untouched until the approved backend gate passes.
