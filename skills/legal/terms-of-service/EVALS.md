# Evals: terms-of-service

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write usable terms.”

**Pass when:**
- Readable by non-lawyers
- Contact listed
- Reviewed by a professional

## Scenario 2: repair
**Prompt:** “Here is the current state: Copy another company’s terms. Improve it.”

**Pass when:**
- The result moves toward: Write your own and have them reviewed
- Readable by non-lawyers
- Contact listed
- Reviewed by a professional

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use plain language
- The agent says what it skipped and why
