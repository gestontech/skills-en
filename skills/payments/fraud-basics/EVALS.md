# Evals: fraud-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: reduce payment fraud.”

**Pass when:**
- Use the provider fraud tools
- Check address and card verification
- Watch for patterns such as many failures

## Scenario 2: repair
**Prompt:** “Here is the current state: Ship every order automatically. Improve it.”

**Pass when:**
- The result moves toward: Risk score review and 3D Secure for high-risk orders
- Use the provider fraud tools
- Check address and card verification
- Watch for patterns such as many failures

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the provider fraud tools
- The agent says what it skipped and why
