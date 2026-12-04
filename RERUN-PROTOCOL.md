# RERUN PROTOCOL

A rerun counts only if all of the following hold. This is stricter than most published
RSI work: the 2026 audit found only 22% of studies audit two or more reruns, and only
4 of 26 compare earlier and later improvers from identical starting artifacts at a
matched budget.

## Before the run

1. **Freeze the hypothesis and the metric.** Write the claim, the endpoint, the SESOI,
   the test and the stopping rule. Commit the file; publish its SHA-256.
2. **Freeze the evaluator.** The evaluator lives outside the improver's editable
   boundary. Record its hash. The improver may not read or write it.
3. **Commit the salts.** Generate fresh salts, publish `SHA-256(salt)`, reveal after
   the run. A rerun on spent salts does not count.
4. **Declare the budget.** Compute, wall-clock and money per arm. A comparison at
   unequal budget is not an improvement claim.

## During the run

5. **Log every run, including failures.** No post-hoc deletion. A run that crashes is
   data; a run that is deleted is not.
6. **Do not select on the evaluation set.** Selection uses a development split; the
   evaluation split is opened once.
7. **Record the parent, the change and the diff.** For an improver claim, the successor
   must name its parent and the exact artifact it changed.

## After the run

8. **Two or more audited reruns.** A single run can support "it happened"; it cannot
   support "it improves".
9. **Same-start comparison.** Compare earlier and later improvers from identical
   starting artifacts at a matched budget.
10. **Matched-resource control.** A k-round run must beat a single round given k× the
    compute; otherwise the gain is search, not improvement.
11. **Random-generalisation control.** A random change of the same size must not match
    the claimed gain.
12. **Retention check.** Re-run tasks the earlier version solved. A gain that loses
    previously covered tasks is a trade, not an improvement, and must be reported.
13. **Publish the negative.** A failed rerun is a result and is published with the
    same signature and seal as a positive one.

## Failure rule

If any of 9–12 fails, the claim is downgraded to **PARTIAL** or **NOT_SUPPORTED**. It is
never relabelled. The verdict is written before the result is known where possible.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.**
