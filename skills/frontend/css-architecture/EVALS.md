# Evals: css-architecture

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep styles maintainable.”

**Pass when:**
- No selector deeper than 3 levels
- No important flags
- Tokens used

## Scenario 2: repair
**Prompt:** “Here is the current state: Override with important everywhere. Improve it.”

**Pass when:**
- The result moves toward: Scoped styles and tokens
- No selector deeper than 3 levels
- No important flags
- Tokens used

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One naming approach
- The agent says what it skipped and why
