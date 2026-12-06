# Evals: crash-reporting

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: know when the app breaks.”

**Pass when:**
- Test crash received
- Releases tagged
- Alert on new crash types

## Scenario 2: repair
**Prompt:** “Here is the current state: Learn about crashes from reviews. Improve it.”

**Pass when:**
- The result moves toward: Dashboard with alerts
- Test crash received
- Releases tagged
- Alert on new crash types

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Install crash reporting before launch
- The agent says what it skipped and why
