# Evals: customer-support

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: efficient support.”

**Pass when:**
- Delay measured
- Templates ready
- Repeated issues fixed

## Scenario 2: repair
**Prompt:** “Here is the current state: Reply after three days. Improve it.”

**Pass when:**
- The result moves toward: Reply within an hour
- Delay measured
- Templates ready
- Repeated issues fixed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Reply within 24 hours
- The agent says what it skipped and why
