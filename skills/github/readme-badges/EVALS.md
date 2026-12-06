# Evals: readme-badges

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: useful badges.”

**Pass when:**
- Badges up to date
- Links alive
- No clutter

## Scenario 2: repair
**Prompt:** “Here is the current state: Fifteen badges. Improve it.”

**Pass when:**
- The result moves toward: Four badges
- Badges up to date
- Links alive
- No clutter

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Four badges at most
- The agent says what it skipped and why
