# Evals: incident-response

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle incidents calmly.”

**Pass when:**
- Name an incident lead
- Communicate status on a schedule
- Fix first, find the cause after

## Scenario 2: repair
**Prompt:** “Here is the current state: Everyone debugs at once with no coordination. Improve it.”

**Pass when:**
- The result moves toward: A lead, a channel and updates every 30 minutes
- Name an incident lead
- Communicate status on a schedule
- Fix first, find the cause after

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Name an incident lead
- The agent says what it skipped and why
