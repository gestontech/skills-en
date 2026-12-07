# Evals: tool-calling-design

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: design tools for models.”

**Pass when:**
- Names are verbs
- Schemas validated
- Errors readable

## Scenario 2: repair
**Prompt:** “Here is the current state: One tool with a mode string. Improve it.”

**Pass when:**
- The result moves toward: Separate focused tools
- Names are verbs
- Schemas validated
- Errors readable

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Few tools with clear names
- The agent says what it skipped and why
