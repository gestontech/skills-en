# Evals: source-evaluation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: judge source quality.”

**Pass when:**
- Author known
- Date recent
- Bias considered

## Scenario 2: repair
**Prompt:** “Here is the current state: Trust the first search result. Improve it.”

**Pass when:**
- The result moves toward: Compare three sources
- Author known
- Date recent
- Bias considered

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Prefer primary sources
- The agent says what it skipped and why
