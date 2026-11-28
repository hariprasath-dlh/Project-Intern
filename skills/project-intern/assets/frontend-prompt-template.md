# External frontend prompt — template

Generate only after approved backend is complete and verified. Replace placeholders from actual backend code and approved UI brief. Compact single-shot prompt; no secrets or unsupported features. Adapt to selected tool/credit budget, verify current limitations and do not guarantee cost.

```text
Build an exportable [framework/tool-supported] frontend for [product]: [one-line purpose].
Scope: frontend only; use existing backend. Do not create a new backend, database, auth provider or invented endpoints.
Design: [approved style, colors, typography, layout, responsive behavior].
Screens/actions: [screen → essential controls → actual action → state].
API: configurable public base URL [safe variable]; [method/path, auth, required request fields, response fields, errors per essential operation].
Auth: [actual sign-in/session/role rules, expiration/error handling].
UX: [loading, empty, error, validation, success, accessibility, keyboard/mobile].
Deliverable: clean reusable components, approved dependencies, runnable export, integration-ready API client; no hardcoded secrets. If backend unreachable, isolate necessary temporary fixtures behind a replaceable adapter and label them; do not claim real integration.
Do not add unapproved features. Prioritize all required flows; avoid decorative extras.
```
