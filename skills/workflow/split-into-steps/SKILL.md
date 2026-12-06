---
name: split-into-steps
description: Split a spec into small testable steps in the right order. Use before coding.
disable-model-invocation: true
---

# split-into-steps

## Goal
Move forward in small steps that each work end to end.

## When to use
After write-the-spec, or for any work longer than an hour.

## Steps
1. Read SPEC.md.
2. Find the smallest version that crosses the whole journey (screen, logic, data).
3. Write one step per line: visible result and how to verify it.
4. Mark which step blocks another.
5. Order them: biggest risk first.

## Rules
- One step is under one hour.
- Every step can be demonstrated, not just “code written”.
- No “prepare the architecture” step without a visible result.

## Expected output
A STEPS.md file with checkboxes.

## Evals
See [EVALS.md](EVALS.md).
