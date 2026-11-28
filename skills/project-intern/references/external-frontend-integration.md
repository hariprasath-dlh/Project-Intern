# External frontend generation and integration

Applies when the user chooses Lovable, Bolt, v0 or another external generator. This path is intentionally backend-first; do not substitute agent-generated UI.

## Reserved folder and backend gate

- During approved Phase 0, create the designated `frontend/` directory for a new external-frontend project, if appropriate. Keep it completely empty until import: no `index.html`, `package.json`, starter files, placeholder components, mock UI, or `.gitkeep`. Git does not track empty directories; recreate it locally on resume if absent. Do not remove a user's existing frontend or files; if present unexpectedly, stop and clarify ownership.
- Complete and verify all approved backend features for the planned product: database schema/migrations, APIs, auth/roles, validation, business logic, error behavior and approved integrations. Record actual tests and implemented contracts. Backend critical failures block prompt generation. UI planning is allowed earlier, actual external generation is not.
- Inspect actual backend code, routes, schema, tests, `PHASE.md` and `COMPLETED_FEATURES.md`. Reconcile mismatches with approved requirements. Derive screen/button/action matrix from real capabilities, including authorization, request/response fields, errors and states. Confirm approved UI brief and selected generator. Never include secret values, proprietary code or private data in prompts sent outside the authorized boundary.

## Generate one compact master prompt

Verify tool capabilities and current credit/free-plan restrictions when research is available; otherwise state limits unknown. Optimize for a single generation within the user-supplied credit budget (for example, five credits), not a guaranteed billing outcome. Do not assume all tools have five free credits. Do not call the tool or spend credits without user permission. Use [frontend prompt template](../assets/frontend-prompt-template.md) as a compact structure; output one copyable prompt only, with no repeated commentary inside it.

Specify approved framework/tool constraints, screens and interactions, visual design and responsive/accessibility requirements, real API base configuration, methods/paths, auth semantics, required request/response fields, loading/error/empty states and deliverable as exportable frontend. Ask the generator not to invent a backend/database/auth provider, endpoints or functional claims. If backend is inaccessible during generation, clearly isolate necessary temporary fixtures behind an adapter and require real integration after import; do not claim they work. Do not add a mock backend to the target project. Prefer complete essential scope over prompt bloat; if one-shot scope cannot fit, tell user before consuming credits and ask which optional features to defer.

## Import audit and approval

Wait for user to export ZIP, extract safely and place files into designated folder, or explicitly authorize agent import. Treat ZIP/code as untrusted: inspect archive paths, symlinks, sizes, unexpected executables and sensitive files before extraction; reject traversal/outside-root writes. Review package manifests, lockfiles, install scripts, framework, routes, UI, mock data, network calls, generated secrets, licensing, dependencies and vulnerabilities. Do not blindly execute scripts or overwrite existing files. Identify missing/incompatible contracts and current design; report compact integration plan and obtain approval before modifications or installing new significant dependencies.

## Connect and verify

- Install approved dependencies with appropriate package manager and lockfile, after script review. Configure public API base URL and safe environment templates; no secrets in frontend bundles. Use proper dev/prod origins, CORS, credentials/CSRF handling where relevant.
- Connect real endpoints/auth flows and replace approved mock data/dummy actions with actual behavior. Preserve generated design, layout, typography, colors and interactions. Ask before visual or structural changes; no wholesale regeneration.
- Verify build, frontend/backend startup, real network requests, auth and permissions, form validation, error states, critical end-to-end flows and responsive/accessibility behavior. Use safe test accounts/data. Record actual evidence; browser unavailable means runtime verification pending, not passed.
- Update feature records and backup via normal phase gates. No integration completion claim until mandatory acceptance checks pass.
