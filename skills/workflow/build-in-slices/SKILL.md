---
name: build-in-slices
description: Build the project one step at a time with verification at each step. Use with STEPS.md.
disable-model-invocation: true
---

# build-in-slices

## Goal
Deliver working code at every step.

## When to use
When STEPS.md exists.

## Steps
1. Take the first unchecked step.
2. Announce what you will do in two lines.
3. Make the smallest change that achieves it (use simple-tdd when possible).
4. Run checks: tests, types, a real launch.
5. Check the box and make a short commit.
6. Move on only if everything is green.

## Rules
- Never two steps at once.
- If a check fails twice, use diagnose-a-bug.
- Do not edit STEPS.md without saying so.

## Expected output
Checked step, commit, check results.

## Evals
See [EVALS.md](EVALS.md).
