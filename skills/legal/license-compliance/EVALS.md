# Evals: license-compliance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: respect open-source licenses.”

**Pass when:**
- License list generated
- Notices included
- Scan in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: Ignore licenses until a complaint. Improve it.”

**Pass when:**
- The result moves toward: Generate a license report
- License list generated
- Notices included
- Scan in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: List every dependency’s license
- The agent says what it skipped and why
