# COMPLETED_FEATURES.md — [Project name]

> Verified history only. Replace placeholders; remove the example row before recording real features. Keep incomplete items in the pending section. Never store credentials or confidential evidence.

- Plan revision: [revision]
- Current phase: [phase ID]
- Last verified feature: [none / ID]
- Last verified phase: [none / ID]
- Next pending feature: [ID]
- Backup status: [not configured / pending / failed / verified / approved exception]

## Chronological verified feature history

Append a row per verified feature, grouped by phase when useful. Link to evidence and requirement IDs. Do not claim a test passed if it did not run.

| Date | Phase / feature / requirement IDs | Verified feature and actual change | Changed paths | Test evidence and environment | Limitations / baseline attribution |
|---|---|---|---|---|---|
| [date] | [P-01 / F-001 / R-001] | [actual completed behavior] | [paths] | [command, PASS result/count, environment] | [none or actual limitation] |

## Corrections / invalidated verification

Append date, original feature ID, discrepancy or regression, evidence, revised status and approved action; preserve the historical entry.

## Phase summaries and backup receipts

| Phase | Verification outcome | Known issues / approval | Local commit / remote branch | Backup result |
|---|---|---|---|---|
| [ID] | [actual outcome] | [actual exception or none] | [known SHA or pending] | [actual status] |

Record remote receipt in phase report after pushing; reconcile from actual Git state on resume. Do not create recursive commits solely to record the SHA of the commit containing its own record.

## Pending work / blockers (not completed)

- [next feature / phase, dependency, reason, approval required]
- [failed / NOT RUN required checks, action]
