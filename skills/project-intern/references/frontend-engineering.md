# Frontend engineering

Confirm frontend ownership and approved UI brief first. Agent-owned UI can be built in the approved sequence; external UI may only be integrated after import and explicit integration approval. Never create a fallback scaffold in a reserved empty frontend folder.

1. Inspect existing conventions and package scripts. Use the approved framework and components; install only necessary approved dependencies. Keep presentation, data access and business state separated as appropriate.
2. Implement screens and routes in small vertical slices. Use semantic elements, accessible labels/focus, responsive layout and consistent design tokens. Add reusable components only when they reduce actual duplication. Avoid unnecessary state libraries and complex animations.
3. Bind UI actions to typed/validated real API contracts, not guessed endpoints. Handle request lifecycle, cancellation, validation, errors, empty results, retry, expired session and permissions. Keep secrets server-side; browser-public config is not secret storage. Do not bypass server authorization.
4. Preserve approved visuals and existing behavior. For imported frontend, make narrowly scoped functional changes and request approval for visual/structural changes. Remove mock behavior only where real integration is approved; label intentional demos explicitly.
5. Verify through available browser/device tools: desktop/tablet/mobile sizes, real navigation and actions, keyboard/focus, accessibility, console, network status/payload, layout overflow and performance. Test critical user flows with real test data, including failures. When browser tools are unavailable, run available builds/tests, provide manual steps and mark runtime UI unverified.

Exit: approved UI acceptance criteria mapped to actual checks, no critical defects, no fabricated end-to-end result. Do not report a build alone as proof of UI or integration correctness.
