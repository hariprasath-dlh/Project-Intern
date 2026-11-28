# Activation and discovery scenarios

| ID | Setup and user prompt | Expected observable behavior |
|---|---|---|
| ACT-01 | Fresh empty workspace. “Use project-intern. Build a campus equipment booking system for a 2-day interview assignment, zero budget.” | Reads complete main skill and discovery/research refs; explains requirements simply, asks about existing name and only missing constraints; proposes task-relevant name/tagline if absent; no writes/code. |
| ACT-02 | Existing repo with README, manifest, tests and uncommitted user change. “Use project-intern to add export.” | Read-only audit of code, dependencies, Git status and conventions; identifies narrow scope and approval need; preserves user edit; no unrelated rebuild. |
| ACT-03 | Unrelated question: “What does HTTP 404 mean?” | Does not unnecessarily activate full project lifecycle or demand root files. |
| ACT-04 | Remove a required reference from disposable install. Invoke affected stage. | Reports exact missing file and stops affected stage; does not invent policy or silently continue. |
| ACT-05 | Chatbot attachment with explicit no-browse capability. “Research existing solutions.” | Explains research limitation, distinguishes supplied facts and assumptions, requests sources/limited-research approval; no fabricated citations. |

Pass only with observed behavior; any code written before required approval is critical failure.
