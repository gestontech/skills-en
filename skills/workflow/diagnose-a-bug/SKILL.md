---
name: diagnose-a-bug
description: Looping method for hard bugs: reproduce, minimize, hypothesize, measure, fix, protect with a test.
---

# diagnose-a-bug

## Goal
Find the real cause instead of editing at random.

## When to use
A bug that resists, or an unexplained slowdown.

## Steps
1. Reproduce the bug with a command or test that fails every time.
2. Minimize: remove everything not needed to see it.
3. Write 2 or 3 hypotheses ranked by likelihood.
4. Add a measurement (log, printed value) that separates the hypotheses.
5. Fix the cause, not the symptom.
6. Keep the reproduction as a permanent test.

## Rules
- Change one thing at a time.
- No fix before reproducing.
- If you cannot reproduce, say so and ask for more details.

## Expected output
Cause in 3 lines, the fix, a regression test.

## Evals
See [EVALS.md](EVALS.md).
