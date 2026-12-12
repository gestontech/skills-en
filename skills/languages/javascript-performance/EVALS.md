# Evals: javascript-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up JavaScript code.”

**Pass when:**
- Profile with the browser and Node profilers before changing code
- Avoid work inside hot loops and unneeded re-renders
- Change one thing and measure again

## Scenario 2: repair
**Prompt:** “Here is the current state: Optimize the part that looks slow without measuring. Improve it.”

**Pass when:**
- The result moves toward: A profile from the browser and Node profilers and one measured change
- Profile with the browser and Node profilers before changing code
- Avoid work inside hot loops and unneeded re-renders
- Change one thing and measure again

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Profile with the browser and Node profilers before changing code
- The agent says what it skipped and why
