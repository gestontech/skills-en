# Evals: pagination

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: page through big lists.”

**Pass when:**
- Never return an unbounded list
- Prefer cursors for large or changing data
- Return the next cursor and a total only if cheap

## Scenario 2: repair
**Prompt:** “Here is the current state: SELECT everything and send it all. Improve it.”

**Pass when:**
- The result moves toward: limit 20 with a next_cursor value
- Never return an unbounded list
- Prefer cursors for large or changing data
- Return the next cursor and a total only if cheap

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never return an unbounded list
- The agent says what it skipped and why
