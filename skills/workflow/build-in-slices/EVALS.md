# Evals: build-in-slices

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build the project one step at a time with verification at each step.”

**Pass when:**
- Take one step from STEPS.md at a time
- Write or run a check before moving on
- Commit after each verified step

## Scenario 2: repair
**Prompt:** “Here is the current state: Build all ten steps in one pass, then test. Improve it.”

**Pass when:**
- The result moves toward: Step 3 built, test passes, commit made, then step 4
- Take one step from STEPS.md at a time
- Write or run a check before moving on
- Commit after each verified step

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Take one step from STEPS.md at a time
- The agent says what it skipped and why
