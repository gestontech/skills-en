# Evals: ocaml-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test ocaml code.”

**Pass when:**
- Properties written
- Expect tests reviewed
- CI green

## Scenario 2: repair
**Prompt:** “Here is the current state: Only manual runs. Improve it.”

**Pass when:**
- The result moves toward: dune test
- Properties written
- Expect tests reviewed
- CI green

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Alcotest or ppx_expect
- The agent says what it skipped and why
