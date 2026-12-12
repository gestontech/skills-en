# Evals: data-privacy-pipeline

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect personal data in pipelines.”

**Pass when:**
- Classify personal data fields
- Minimize and pseudonymize early
- Restrict access to raw data

## Scenario 2: repair
**Prompt:** “Here is the current state: Copy raw personal data to every dataset. Improve it.”

**Pass when:**
- The result moves toward: Hashed ids in analytics tables
- Classify personal data fields
- Minimize and pseudonymize early
- Restrict access to raw data

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Classify personal data fields
- The agent says what it skipped and why
