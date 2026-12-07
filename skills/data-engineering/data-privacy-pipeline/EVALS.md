# Evals: data-privacy-pipeline

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: protect personal data in pipelines.”

**Pass when:**
- Fields minimized
- Identifiers protected
- Deletion tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Copy production data to analytics unmodified. Improve it.”

**Pass when:**
- The result moves toward: Pseudonymize before loading
- Fields minimized
- Identifiers protected
- Deletion tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Minimize collected fields
- The agent says what it skipped and why
