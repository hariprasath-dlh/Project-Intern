# Documentation, final audit and handover

Before declaring completion, re-read the original task, `PHASE.md`, `COMPLETED_FEATURES.md`, actual code, configuration and evidence. Map every requirement ID to feature, phase, implementation path and test result. Check actual output against rubric and product success criteria; identify failed, missing, deferred, N/A and unverified items. Do not conceal discrepancies. Resolve critical issues within approved scope or request revised plan; final acceptance is separate from deployment authorization.

## Senior-quality project documentation

Write a clear, professional README for new developers, reviewers and recruiters, with deeper docs only when needed. Base every statement on actual implemented work and verified records. Use concise tables/diagrams and reproducible commands, not marketing filler. Include applicable sections:

- Project name, tagline, overview, original problem statement (redacted if confidential), objectives, target users and existing-system gaps.
- Proposed and actual solution, core features, user flows, final output, architecture/data flow and technology stack with rationale.
- Folder structure, setup prerequisites, dependency versions/lockfiles, clone/install/run commands, environment variable names with safe placeholders, database migrations and synthetic seed instructions.
- API contracts, schema and authentication behavior, examples, testing strategy and actual results, how to rerun checks, limitations and troubleshooting.
- Phase workflow, actual development history, technical challenges faced and resolutions, meaningful design decisions, verified individual/team contributions (distinguish user, agent and third-party work), deployment steps, verified live links/screenshots if available, monitoring/recovery/maintenance, future improvements and license if authorized.

Do not invent struggles, contribution attribution, metrics, screenshots, working URLs, badges or successful checks. Do not expose private repo URLs, credentials or confidential project materials without authorization. Use correct relative links. Test setup instructions from a clean safe environment where feasible; disclose if not tested. Update README during significant changes and finalize after audit/deployment or approved non-deployment.

## Final delivery report

Provide a short status: requirements verified/total, key completed features, test/build commands and actual results, known issues, unverified items, run/demo instructions, deployment and backup status, links and maintenance/rollback guidance. If relevant, include project-specific architecture explanation, technical trade-offs, actual challenges, likely interview questions and concise demo steps. Obtain final user acceptance; distinguish technically verified, backed up, deployed and accepted states. Commit/push approved documentation under the Git policy; do not claim remote backup until verified.
