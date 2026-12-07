# Evals: comparing-options

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: compare choices fairly.”

**Pass when:**
- Criteria written first
- Weights stated
- Trade-offs explicit

## Scenario 2: repair
**Prompt:** “Here is the current state: Pick the favorite then justify. Improve it.”

**Pass when:**
- The result moves toward: Score all options on the same criteria
- Criteria written first
- Weights stated
- Trade-offs explicit

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: List criteria before looking at options
- The agent says what it skipped and why
