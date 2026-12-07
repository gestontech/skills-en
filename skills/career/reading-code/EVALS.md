# Evals: reading-code

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: read unfamiliar code.”

**Pass when:**
- Flow sketched
- One path traced
- Questions listed

## Scenario 2: repair
**Prompt:** “Here is the current state: Read files in alphabetical order. Improve it.”

**Pass when:**
- The result moves toward: Trace one request from start to finish
- Flow sketched
- One path traced
- Questions listed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Start from the entry point
- The agent says what it skipped and why
