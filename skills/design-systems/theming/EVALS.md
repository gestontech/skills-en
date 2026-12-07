# Evals: theming

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: support multiple themes.”

**Pass when:**
- Contrast passes in all themes
- Components unchanged
- Preference honored

## Scenario 2: repair
**Prompt:** “Here is the current state: Copy components per theme. Improve it.”

**Pass when:**
- The result moves toward: Swap token values
- Contrast passes in all themes
- Components unchanged
- Preference honored

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use semantic tokens
- The agent says what it skipped and why
