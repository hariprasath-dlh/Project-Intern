# Contributing to Project Intern

Thanks for helping improve a portable, human-controlled engineering workflow. Prefer small, evidence-driven changes over additional rules that duplicate existing policy.

## Workflow

1. Open an issue with the failing scenario, client/model/version, expected behavior and sanitized observed behavior. Never attach secrets or proprietary tasks.
2. Identify the responsible module. Keep critical invariants in the entry file and specialist detail in its reference. For shared planning, edit canonical references, not generated chatbot output.
3. Add or update scenario evaluations for the affected behavior. If editing tooling, add a failing automated test before the fix where applicable.
4. Run `python tools/build_chatbot.py` and `python -m unittest discover -s tests -p 'test_*.py'` from the repository root. Review the generated diff. Validate YAML with an Agent Skills validator where available.
5. Run relevant live agent scenarios in disposable workspaces and record actual model/client, version, prompt, evidence, outcome and limitations. Never substitute static checks for live results.
6. Submit a focused PR describing the change, trade-offs, tests and compatibility impact. Use meaningful commit messages and avoid unrelated changes.

## Release policy

Use semantic versioning: patch for compatible corrections, minor for backward-compatible features, major for breaking workflow or handover changes. Update the manifest version, chatbot header, handover template and shared contract versions where applicable, README, changelog, compatibility notes and version assertions in tests. Keep the skill-local LICENSE identical to the root license. Regenerate the chatbot and run all static checks plus applicable behavior evaluations. Record untested clients as such. A maintainer reviews and authorizes release publication and tagging; never silently rewrite published history. Keep the `project-intern` directory name stable unless intentionally making a breaking change.

By contributing, you agree that your contribution is distributed under the MIT license. Report security concerns privately to the maintainer through an available GitHub private reporting mechanism; do not post secret values publicly.
