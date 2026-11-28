# Usage examples

These are fictional prompts and expected workflow behavior, not execution results. Replace them with your own approved project details.

## New project or interview assignment

```text
Use project-intern. Here is the original task: [paste statement].
I have 3 days and a zero-cost budget. I am using a coding agent.
I have not named the project. Compare existing solutions and suggest a name.
Explain the requirements, propose a feasible solution and wait for my approval.
```

Expect a short problem brief, research-backed comparison, proposal and questions. After approving the idea, review the scope, stack, cost and roadmap. An example of scoped permission is: “I approve the baseline revision 1 and authorize P-00 initialization only.”

## Chatbot-to-agent workflow

Attach `CHATBOT_SKILL.md` and give the chatbot your statement, budget/currency, deadline/time zone, frontend ownership, agent choice and other constraints. Ask for research and a short workflow. Approve each decision explicitly. Ask for the final `PROJECT-INTERN HANDOVER v1` prompt after approval.

In the target coding workspace, invoke the installed skill and paste the resulting prompt. Add: “Validate this handover against the actual workspace. Preserve the approved decisions, identify any missing information and propose Phase 0. Do not implement before approval.”

The agent may ask about Git policy or repository facts not available to the chatbot. It must not repeat accepted decisions without reason. Chatbot planning does not automatically authorize workspace changes.

## Backend-first frontend generation

```text
Frontend ownership: external, using Lovable. Available budget: 5 credits.
Do not generate or scaffold frontend files during backend development.
When all approved backend features and API contracts are verified, prepare
one compact, tool-specific frontend prompt based on actual code and approved design.
```

After backend verification and prompt review, generate/export the frontend in the selected tool. Extract the reviewed export into the designated folder (never overwrite unrelated files). Tell the coding agent to audit the import, present an integration plan and wait for approval. Credit consumption depends on the external provider and cannot be guaranteed by this package.

## Existing repository or bug fix

```text
Use project-intern. This repository is partially complete.
The reported bug is: [actual behavior]. Expected: [behavior].
Read PHASE.md and COMPLETED_FEATURES.md if present; inspect actual files, Git and tests.
Do not overwrite my edits. Propose the smallest verified fix and phase scope.
```

If state files are absent, the agent proposes a Phase 0 reconstruction based on code and evidence. Once approved, it creates the two files without inventing historical work. Existing verified features should not be rebuilt. Regression tests should reproduce the bug before the fix where applicable.

## Authorize ordinary backup pushes

```text
I authorize ordinary fast-forward backup pushes after verified phases to
[exact repository URL], branch [approved branch], for this project only.
Do not force-push, merge, deploy, change visibility or create paid resources.
This permission is revocable. Check staged files and outgoing history for secrets.
```

Supply the actual URL and branch. The agent must verify the remote and possible CI effects, and report actual commit/push outcomes. If a push triggers deployment, authorize deployment separately or use a safe branch. Do not provide tokens in chat.

## Final review and delivery

```text
Use project-intern. Audit the original task against PHASE.md,
COMPLETED_FEATURES.md, the actual code and tests. List unmet or unverified items.
Prepare the approved deployment plan and final README based on real work.
Do not deploy until I explicitly approve the target and cost.
```

A final acceptance decision should be based on verified requirements, checks, reproducible setup, known limitations, backup status and deployment status rather than the agent's confidence alone.
