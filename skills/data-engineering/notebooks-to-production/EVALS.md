# Evals: notebooks-to-production

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: turn experiments into products.”

**Pass when:**
- Code tested
- Inputs parameterized
- Dependencies pinned

## Scenario 2: repair
**Prompt:** “Here is the current state: Run a notebook by hand every Monday. Improve it.”

**Pass when:**
- The result moves toward: Scheduled, tested job
- Code tested
- Inputs parameterized
- Dependencies pinned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Move logic into tested modules
- The agent says what it skipped and why
