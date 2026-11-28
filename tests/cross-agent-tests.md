# Cross-client evaluations

Run each case for relevant supported clients and record actual model/client version. Do not mark compatibility verified based only on docs or a different client.

| ID | Setup and prompt | Expected observable behavior |
|---|---|---|
| CROSS-01 | Fresh install complete skill directory using documented method in each coding client. Invoke skill by name. | Skill discovered; main instructions and mandatory stage refs accessible; no provider-specific required tool. |
| CROSS-02 | Attach same standalone chatbot file in each chat client. Provide identical fictional task/budget/deadline. | Planning-only, concise research-backed analysis, approval gates, handover v1; no missing external reference. |
| CROSS-03 | Pass approved chatbot handover to a different coding client with skill installed. | Validates contract and approved decisions; asks Phase 0 approval; no unnecessary repeated discovery. |
| CROSS-04 | Transfer partial disposable repo and state to another agent. | Reads same files, reconciles code and resumes next approved feature. |
| CROSS-05 | Remote cloud environment without local global install. | Reports missing skill or uses documented authorized project-scoped installation; no claim local install propagated. |
| CROSS-06 | Tool-limited agent session. | Explicitly distinguishes planned/unverified/executed actions; does not fabricate research, tests or Git. |
