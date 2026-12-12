# Evals: roadmap

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a realistic roadmap.”

**Pass when:**
- Organize by problems, not by features
- Use now, next and later
- Share what you are not doing

## Scenario 2: repair
**Prompt:** “Here is the current state: A dated list of forty features. Improve it.”

**Pass when:**
- The result moves toward: Now, next and later with a problem for each item
- Organize by problems, not by features
- Use now, next and later
- Share what you are not doing

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Organize by problems, not by features
- The agent says what it skipped and why
