# Evals: clear-prompts

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write good requests.”

**Pass when:**
- Request readable in 30 seconds
- Constraints present
- Example attached

## Scenario 2: repair
**Prompt:** “Here is the current state: “Make a site”. Improve it.”

**Pass when:**
- The result moves toward: “One-page showcase site, mobile first, auto dark theme, 3 offers”
- Request readable in 30 seconds
- Constraints present
- Example attached

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One-sentence goal
- The agent says what it skipped and why
