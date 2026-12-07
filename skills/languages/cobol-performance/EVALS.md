# Evals: cobol-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up cobol batch jobs.”

**Pass when:**
- Fields chosen on purpose
- I/O blocked
- Run times tracked

## Scenario 2: repair
**Prompt:** “Here is the current state: Display fields in heavy arithmetic. Improve it.”

**Pass when:**
- The result moves toward: Binary fields
- Fields chosen on purpose
- I/O blocked
- Run times tracked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use binary or packed fields for arithmetic
- The agent says what it skipped and why
