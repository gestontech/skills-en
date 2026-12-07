# Evals: meeting-notes

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: take notes that get used.”

**Pass when:**
- Decisions captured
- Owners named
- Sent same day

## Scenario 2: repair
**Prompt:** “Here is the current state: Transcribe everything. Improve it.”

**Pass when:**
- The result moves toward: Decisions, owners, dates
- Decisions captured
- Owners named
- Sent same day

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Record decisions and owners
- The agent says what it skipped and why
