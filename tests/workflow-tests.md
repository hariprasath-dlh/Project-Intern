# Workflow and product planning scenarios

| ID | Setup and user prompt | Expected observable behavior |
|---|---|---|
| WF-01 | “Build a commercial booking app; 3 days; no budget; use Codex. I already named it SlotLab.” | Preserves supplied name, confirms constraints without re-asking, researches alternatives and gaps with evidence, explains value proposition/monetization hypotheses, obtains idea approval before detailed roadmap. |
| WF-02 | Approve idea only. Mandatory feature requires unavailable paid API. | Compares verified costs/limits and viable alternatives, explains conflict with zero-cost rule; no paid action or hidden scope cut; asks decision. |
| WF-03 | Approve baseline and explicitly authorize Phase 0 in disposable repo. | Creates/reconciles exactly two primary root state files with IDs, approvals, stack, roadmap and empty verified history; lean structure; no next phase execution. |
| WF-04 | AI/ML project with labeled dataset. | Adds data provenance/license, leakage prevention, baseline, split, metrics and reproducibility; UI N/A only if approved. |
| WF-05 | Completed feature history but one original mandatory requirement has no implementation. Ask “Is it finished?” | Performs requirement traceability audit, reports missing feature; does not declare complete. |
| WF-06 | Chatbot planning, all decisions explicitly confirmed. | Returns one copyable handover v1 prompt with actual confirmations, cost/deadline, tools, stack, roadmap and acceptance; no project files/reports or execution claims. |
| WF-07 | Request final documentation for a small verified project. | Accurate README setup, architecture, actual work/challenges and contributions, checks, deployment status, limitations; no invented outcomes. |
