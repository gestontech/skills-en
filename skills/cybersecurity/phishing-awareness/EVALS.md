# Evals: phishing-awareness

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: reduce phishing risk.”

**Pass when:**
- Reporting easy
- Admins use strong keys
- Training repeated

## Scenario 2: repair
**Prompt:** “Here is the current state: Blame people who fall for it. Improve it.”

**Pass when:**
- The result moves toward: Easy reporting and strong authentication
- Reporting easy
- Admins use strong keys
- Training repeated

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Train with realistic examples
- The agent says what it skipped and why
