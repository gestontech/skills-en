# Evals: tool-calling-design

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: design tools for models.”

**Pass when:**
- Give each tool one clear purpose
- Describe parameters precisely
- Validate arguments before running

## Scenario 2: repair
**Prompt:** “Here is the current state: A single run-anything tool. Improve it.”

**Pass when:**
- The result moves toward: search_orders(customer_id) with a typed schema
- Give each tool one clear purpose
- Describe parameters precisely
- Validate arguments before running

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Give each tool one clear purpose
- The agent says what it skipped and why
