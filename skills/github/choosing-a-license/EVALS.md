# Evals: choosing-a-license

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: choose a license.”

**Pass when:**
- Pick a standard license on purpose
- Match it to how you want others to use the code
- Add a LICENSE file at the root

## Scenario 2: repair
**Prompt:** “Here is the current state: No license, so nobody may use it. Improve it.”

**Pass when:**
- The result moves toward: MIT license file at the repository root
- Pick a standard license on purpose
- Match it to how you want others to use the code
- Add a LICENSE file at the root

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pick a standard license on purpose
- The agent says what it skipped and why
