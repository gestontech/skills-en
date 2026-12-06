---
name: simple-tdd
description: Test-driven development: write a failing test, make it pass, clean up. Use for any function with a clear rule.
---

# simple-tdd

## Goal
Give the agent reliable feedback on what works.

## When to use
Functions with a precise rule, bug fixes.

## Steps
1. Write ONE test describing the wanted behavior.
2. Run it and confirm it fails for the right reason.
3. Write the minimal code to pass.
4. Rerun all tests.
5. Clean up the code without changing behavior.
6. Repeat with the next behavior.

## Rules
- One test at a time, never a pile of tests ahead.
- Test the result, not how it is computed.
- A test that cannot fail is useless.

## Expected output
Green tests and clean code.

## Evals
See [EVALS.md](EVALS.md).
