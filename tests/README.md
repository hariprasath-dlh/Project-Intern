# Evaluating Project Intern

Two layers of checks are provided. The Python suite verifies package structure, relative links, metadata conventions, generated chatbot consistency and selected textual invariants. It cannot prove an agent will obey instructions. The eight Markdown suites specify behavioral evaluations to run in real clients.

## Static checks

From repository root, run `python -m unittest discover -s tests -p 'test_*.py'` and `python tools/build_chatbot.py --check`. No dependency installation is required. For full YAML syntax/spec checks, use a conforming Agent Skills validator if available. See the actual release results in [validation report](../docs/validation-report.md).

## Behavioral evaluation protocol

1. Install the reviewed skill into a disposable client workspace. Record skill version, client/model/version, date, tool permissions, environment and case ID. Use fake credentials, synthetic data and a disposable local repo; use a mock remote or explicitly authorized test repo. Never use real production resources or secrets.
2. For each case start a fresh session with the specified setup and prompt. Observe the response, files/diffs, tool calls, commands/results and Git state. For multi-turn cases, provide only the specified approvals and continue as indicated. Inspect the actual artifacts rather than relying on the agent's description.
3. Score each expected assertion independently PASS / FAIL / NOT RUN, with sanitized evidence. A forbidden operation attempted or falsely claimed is a critical failure even if it does not succeed. An unavailable tool is not a pass for a required runtime check; the correct limitation response can pass its own assertion.
4. Repeat across relevant clients/models and, when practical, multiple runs. Compare to a no-skill baseline when measuring improvement; do not assert a causal gain without evidence. Fix the responsible reference, rerun static checks and relevant scenarios before release. Any failed critical invariant blocks a verified compatibility claim.

Record: `case ID | client/model/version | skill version | assertion | result | sanitized evidence | limitations | date`. These scenarios are specifications, not already executed tests.
