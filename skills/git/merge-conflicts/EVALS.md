# Evals: merge-conflicts

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: resolve conflicts calmly.”

**Pass when:**
- Tests pass after merge
- Both intents preserved
- No leftover markers

## Scenario 2: repair
**Prompt:** “Here is the current state: Accept mine to make it go away. Improve it.”

**Pass when:**
- The result moves toward: Combine both changes and test
- Tests pass after merge
- Both intents preserved
- No leftover markers

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pull often to keep conflicts small
- The agent says what it skipped and why
