# Evals: css-architecture

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep styles maintainable.”

**Pass when:**
- Pick one method and use it everywhere
- Keep specificity low
- Use variables for design values

## Scenario 2: repair
**Prompt:** “Here is the current state: Important flags to override everything. Improve it.”

**Pass when:**
- The result moves toward: A consistent naming system and design variables
- Pick one method and use it everywhere
- Keep specificity low
- Use variables for design values

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pick one method and use it everywhere
- The agent says what it skipped and why
