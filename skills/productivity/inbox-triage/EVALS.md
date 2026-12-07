# Evals: inbox-triage

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle messages calmly.”

**Pass when:**
- Inbox checked three times a day
- Quick replies done
- Subscriptions pruned

## Scenario 2: repair
**Prompt:** “Here is the current state: Check constantly. Improve it.”

**Pass when:**
- The result moves toward: Three fixed check times
- Inbox checked three times a day
- Quick replies done
- Subscriptions pruned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check at set times
- The agent says what it skipped and why
