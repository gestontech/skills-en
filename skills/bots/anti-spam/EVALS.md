# Evals: anti-spam

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect against abuse.”

**Pass when:**
- Limit tested
- Blocking possible
- Abuse log kept

## Scenario 2: repair
**Prompt:** “Here is the current state: Reply to every message without limit. Improve it.”

**Pass when:**
- The result moves toward: Limit and message “Try again in a minute”
- Limit tested
- Blocking possible
- Abuse log kept

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Limit to 10 messages per minute per person
- The agent says what it skipped and why
