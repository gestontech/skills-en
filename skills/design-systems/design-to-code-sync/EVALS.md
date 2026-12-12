# Evals: design-to-code-sync

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep design and code aligned.”

**Pass when:**
- Use the same tokens in design and code
- Automate the export
- Compare design and build regularly

## Scenario 2: repair
**Prompt:** “Here is the current state: Designers and developers keep separate color lists. Improve it.”

**Pass when:**
- The result moves toward: Tokens exported from the design tool to code
- Use the same tokens in design and code
- Automate the export
- Compare design and build regularly

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the same tokens in design and code
- The agent says what it skipped and why
