# Evals: keyword-research

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: find what people actually search.”

**Pass when:**
- Intent labeled
- Targets realistic
- Terms mapped to pages

## Scenario 2: repair
**Prompt:** “Here is the current state: Chase the most competitive keyword. Improve it.”

**Pass when:**
- The result moves toward: Target specific long phrases
- Intent labeled
- Targets realistic
- Terms mapped to pages

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: List topics from customer questions
- The agent says what it skipped and why
