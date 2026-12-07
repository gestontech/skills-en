# Evals: cobol-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test cobol programs.”

**Pass when:**
- Outputs verified
- Paragraphs small
- Samples stored

## Scenario 2: repair
**Prompt:** “Here is the current state: Test only in production runs. Improve it.”

**Pass when:**
- The result moves toward: Sample file tests
- Outputs verified
- Paragraphs small
- Samples stored

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use cobol-check or similar tools
- The agent says what it skipped and why
