# Evals: design-tokens

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: centralize design decisions.”

**Pass when:**
- No raw hex in components
- Tokens documented
- Dark theme swaps tokens only

## Scenario 2: repair
**Prompt:** “Here is the current state: One hex code repeated in forty files. Improve it.”

**Pass when:**
- The result moves toward: One accent variable used everywhere
- No raw hex in components
- Tokens documented
- Dark theme swaps tokens only

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define colors, spacing and radii as tokens
- The agent says what it skipped and why
