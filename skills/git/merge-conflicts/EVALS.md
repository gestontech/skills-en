# Evals: merge-conflicts

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: resolve conflicts calmly.”

**Pass when:**
- Pull often to keep conflicts small
- Understand both changes before resolving
- Run the tests after the merge

## Scenario 2: repair
**Prompt:** “Here is the current state: Accept mine on every conflict. Improve it.”

**Pass when:**
- The result moves toward: Read both sides, combine, run tests, commit
- Pull often to keep conflicts small
- Understand both changes before resolving
- Run the tests after the merge

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pull often to keep conflicts small
- The agent says what it skipped and why
