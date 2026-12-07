# Evals: kotlin-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage kotlin dependencies.”

**Pass when:**
- Verification on
- Scan clean
- Libraries minimal

## Scenario 2: repair
**Prompt:** “Here is the current state: Dynamic version ranges. Improve it.”

**Pass when:**
- The result moves toward: Exact pinned versions
- Verification on
- Scan clean
- Libraries minimal

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a bill of materials
- The agent says what it skipped and why
