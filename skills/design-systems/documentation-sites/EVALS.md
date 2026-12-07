# Evals: documentation-sites

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: document components usefully.”

**Pass when:**
- Examples run
- Guidance included
- Docs updated with code

## Scenario 2: repair
**Prompt:** “Here is the current state: Screenshots only. Improve it.”

**Pass when:**
- The result moves toward: Interactive examples
- Examples run
- Guidance included
- Docs updated with code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Show live examples
- The agent says what it skipped and why
