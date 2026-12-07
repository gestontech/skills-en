# Evals: design-system-foundations

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: start a design system well.”

**Pass when:**
- Audit done
- Tokens defined
- Owner named

## Scenario 2: repair
**Prompt:** “Here is the current state: Build fifty components upfront. Improve it.”

**Pass when:**
- The result moves toward: Start with buttons, inputs, text
- Audit done
- Tokens defined
- Owner named

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Audit existing UI first
- The agent says what it skipped and why
