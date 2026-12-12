# Evals: push-notifications

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: respectful notifications.”

**Pass when:**
- Ask permission after the value is clear
- Send only what is useful and timely
- Let people choose the types they receive

## Scenario 2: repair
**Prompt:** “Here is the current state: Daily we miss you notifications. Improve it.”

**Pass when:**
- The result moves toward: Opt-in for order updates only, with a settings page
- Ask permission after the value is clear
- Send only what is useful and timely
- Let people choose the types they receive

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask permission after the value is clear
- The agent says what it skipped and why
