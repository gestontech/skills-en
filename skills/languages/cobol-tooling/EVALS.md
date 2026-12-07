# Evals: cobol-tooling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep cobol maintainable.”

**Pass when:**
- Source versioned
- Rules documented
- No dead paragraphs

## Scenario 2: repair
**Prompt:** “Here is the current state: Source only on a server. Improve it.”

**Pass when:**
- The result moves toward: Version control
- Source versioned
- Rules documented
- No dead paragraphs

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Follow column and naming conventions
- The agent says what it skipped and why
