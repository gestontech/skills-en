# Evals: crash-reporting

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: know when the app breaks.”

**Pass when:**
- Add crash reporting before the first release
- Capture app version, device and steps leading to the crash
- Alert on new or rising crashes

## Scenario 2: repair
**Prompt:** “Here is the current state: Learn about crashes from one-star reviews. Improve it.”

**Pass when:**
- The result moves toward: A dashboard that shows the top crash and its trend
- Add crash reporting before the first release
- Capture app version, device and steps leading to the crash
- Alert on new or rising crashes

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Add crash reporting before the first release
- The agent says what it skipped and why
