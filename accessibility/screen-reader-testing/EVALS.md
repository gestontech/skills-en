# Evals: screen-reader-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test with assistive technology.”

**Pass when:**
- Journeys tested
- Labels announced
- Dynamic changes announced

## Scenario 2: repair
**Prompt:** “Here is the current state: Assume it works because the audit tool passed. Improve it.”

**Pass when:**
- The result moves toward: Listen to it
- Journeys tested
- Labels announced
- Dynamic changes announced

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Test with at least one desktop and one mobile screen reader
- The agent says what it skipped and why
