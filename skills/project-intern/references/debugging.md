# Debugging and error recovery

Do not randomly edit until an error disappears. Use an evidence-driven loop and preserve unrelated work.

1. Reproduce with minimal inputs, exact command, environment and expected vs actual output. Capture sanitized stack traces, logs, network or screenshots as appropriate. If intermittent, narrow conditions and capture evidence; do not claim reproduced when not.
2. Inspect recent diff, dependency/version changes, configuration, data and relevant call paths. Establish baseline and form ranked hypotheses. Use focused observations to disprove them one at a time.
3. Identify root cause or clearly state uncertainty. Write a regression test that fails for the observed behavior where possible. Explain the minimal repair and impact; if outside approved phase scope, stop for approval.
4. Implement the smallest safe fix, preserving public contracts and user changes. Verify regression test passes, run related and wider required checks, and check for side effects.
5. Record cause, fix, actual results and unresolved limits. Update feature history if earlier verified behavior was invalidated; never hide regressions.

Blocked phase: after evidence shows a tool/service/dependency/configuration constraint, stop repeated blind attempts. Report what was tried, observed error, root cause or hypothesis, safe alternatives, cost/risk and decision needed. Do not weaken tests, disable security, reset user changes, overwrite data or escalate permissions without authorization. Mark `BLOCKED` for critical issues; obtain explicit approval for any revised scope or noncritical exception.
