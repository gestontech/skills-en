# Evals: ocaml-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common OCaml security traps.”

**Pass when:**
- Validate input and avoid Obj.magic
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: Obj.magic value. Improve it.”

**Pass when:**
- The result moves toward: a typed parser
- Validate input and avoid Obj.magic
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Validate input and avoid Obj.magic
- The agent says what it skipped and why
