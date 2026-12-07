# Evals: input-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle input well.”

**Pass when:**
- Controls remappable
- Touch works
- Pause on focus loss

## Scenario 2: repair
**Prompt:** “Here is the current state: Hard-coded keys. Improve it.”

**Pass when:**
- The result moves toward: Action mapping layer
- Controls remappable
- Touch works
- Pause on focus loss

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Support keyboard, pointer and touch
- The agent says what it skipped and why
