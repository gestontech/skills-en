# Evals: bundle-size

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep JavaScript small.”

**Pass when:**
- Measure the bundle with an analyzer
- Split code by route
- Drop unused dependencies

## Scenario 2: repair
**Prompt:** “Here is the current state: Import a whole library for one function. Improve it.”

**Pass when:**
- The result moves toward: Import the single function and lazy load the route
- Measure the bundle with an analyzer
- Split code by route
- Drop unused dependencies

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Measure the bundle with an analyzer
- The agent says what it skipped and why
