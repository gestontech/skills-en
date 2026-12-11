# Evals: investor-updates

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep backers informed.”

**Pass when:**
- Format consistent
- Asks specific
- Sent on schedule

## Scenario 2: repair
**Prompt:** “Here is the current state: Silence until you need money. Improve it.”

**Pass when:**
- The result moves toward: Regular short updates
- Format consistent
- Asks specific
- Sent on schedule

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Send monthly updates
- The agent says what it skipped and why
