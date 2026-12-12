# Evals: input-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle input well.”

**Pass when:**
- Map actions, not raw keys
- Support rebinding
- Buffer inputs briefly

## Scenario 2: repair
**Prompt:** “Here is the current state: Check the W key in thirty places. Improve it.”

**Pass when:**
- The result moves toward: An action called move_up bound in one map
- Map actions, not raw keys
- Support rebinding
- Buffer inputs briefly

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Map actions, not raw keys
- The agent says what it skipped and why
