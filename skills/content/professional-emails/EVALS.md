# Evals: professional-emails

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: professional emails.”

**Pass when:**
- Subject is clear
- Single request
- Proofread

## Scenario 2: repair
**Prompt:** “Here is the current state: “Hi, see attached”. Improve it.”

**Pass when:**
- The result moves toward: “Quote for the showcase site: approval needed by Friday”
- Subject is clear
- Single request
- Proofread

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Precise subject
- The agent says what it skipped and why
