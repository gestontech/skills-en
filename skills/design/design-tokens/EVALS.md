# Evals: design-tokens

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: centralize design decisions.”

**Pass when:**
- Store colors, spacing and type as named tokens
- Name tokens by purpose, such as color-text-muted
- Use tokens everywhere, no raw values

## Scenario 2: repair
**Prompt:** “Here is the current state: Hex codes copied into forty files. Improve it.”

**Pass when:**
- The result moves toward: color-text-muted defined once and referenced
- Store colors, spacing and type as named tokens
- Name tokens by purpose, such as color-text-muted
- Use tokens everywhere, no raw values

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Store colors, spacing and type as named tokens
- The agent says what it skipped and why
