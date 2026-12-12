# Evals: data-retention

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep data only as long as needed.”

**Pass when:**
- Decide how long each kind of data is needed
- Delete or anonymize after that
- Automate the deletion

## Scenario 2: repair
**Prompt:** “Here is the current state: Keep all data forever. Improve it.”

**Pass when:**
- The result moves toward: Logs deleted after 30 days, accounts after closure
- Decide how long each kind of data is needed
- Delete or anonymize after that
- Automate the deletion

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Decide how long each kind of data is needed
- The agent says what it skipped and why
