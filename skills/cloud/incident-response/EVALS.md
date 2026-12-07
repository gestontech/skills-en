# Evals: incident-response

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle incidents calmly.”

**Pass when:**
- Lead named
- Updates sent
- Timeline recorded

## Scenario 2: repair
**Prompt:** “Here is the current state: Everyone debugs in parallel in chat. Improve it.”

**Pass when:**
- The result moves toward: One lead, one channel
- Lead named
- Updates sent
- Timeline recorded

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Name an incident lead
- The agent says what it skipped and why
