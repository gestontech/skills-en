# Evals: error-boundaries

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: contain failures.”

**Pass when:**
- Catch failures at the edge of each feature
- Show a fallback instead of a blank page
- Report the error with context

## Scenario 2: repair
**Prompt:** “Here is the current state: One failed widget crashes the whole page. Improve it.”

**Pass when:**
- The result moves toward: A widget error shows a fallback and the page lives
- Catch failures at the edge of each feature
- Show a fallback instead of a blank page
- Report the error with context

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Catch failures at the edge of each feature
- The agent says what it skipped and why
