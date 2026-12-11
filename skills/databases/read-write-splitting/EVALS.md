# Evals: read-write-splitting

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: split reads and writes carefully.”

**Pass when:**
- Routing explicit
- Lag handled
- Transactions consistent

## Scenario 2: repair
**Prompt:** “Here is the current state: Random routing. Improve it.”

**Pass when:**
- The result moves toward: Explicit rules
- Routing explicit
- Lag handled
- Transactions consistent

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Route writes to the primary
- The agent says what it skipped and why
