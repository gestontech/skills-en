# Evals: icons

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use consistent icons.”

**Pass when:**
- Use one icon set with one stroke style
- Pair icons with text for unclear actions
- Keep sizes on a fixed scale

## Scenario 2: repair
**Prompt:** “Here is the current state: Three icon packs with mixed styles. Improve it.”

**Pass when:**
- The result moves toward: One outline set, labels on ambiguous icons
- Use one icon set with one stroke style
- Pair icons with text for unclear actions
- Keep sizes on a fixed scale

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use one icon set with one stroke style
- The agent says what it skipped and why
