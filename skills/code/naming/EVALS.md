# Evals: naming

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: names that speak.”

**Pass when:**
- Names understood without comments
- Consistency
- No abbreviation

## Scenario 2: repair
**Prompt:** “Here is the current state: d, tmp, data2. Improve it.”

**Pass when:**
- The result moves toward: delayInSeconds, isCartActive
- Names understood without comments
- Consistency
- No abbreviation

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Verbs for functions, nouns for data
- The agent says what it skipped and why
