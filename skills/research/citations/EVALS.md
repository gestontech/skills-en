# Evals: citations

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: cite properly.”

**Pass when:**
- Every claim sourced
- Quotes short
- List complete

## Scenario 2: repair
**Prompt:** “Here is the current state: Unattributed numbers. Improve it.”

**Pass when:**
- The result moves toward: Number with source and date
- Every claim sourced
- Quotes short
- List complete

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Cite the specific page or section
- The agent says what it skipped and why
