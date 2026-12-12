# Evals: notebooks-to-production

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: turn experiments into products.”

**Pass when:**
- Move logic into tested modules
- Parameterize paths and settings
- Pin dependencies

## Scenario 2: repair
**Prompt:** “Here is the current state: Run the notebook by hand every Monday. Improve it.”

**Pass when:**
- The result moves toward: A packaged job with tests and a scheduler
- Move logic into tested modules
- Parameterize paths and settings
- Pin dependencies

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Move logic into tested modules
- The agent says what it skipped and why
