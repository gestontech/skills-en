# Evals: ocaml-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use ocaml concurrency.”

**Pass when:**
- No data races
- Library consistent
- State isolated

## Scenario 2: repair
**Prompt:** “Here is the current state: Mix two async libraries. Improve it.”

**Pass when:**
- The result moves toward: Pick one
- No data races
- Library consistent
- State isolated

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use domains for parallelism on OCaml 5
- The agent says what it skipped and why
