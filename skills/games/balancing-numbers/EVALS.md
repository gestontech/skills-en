# Evals: balancing-numbers

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: balance game numbers.”

**Pass when:**
- Put numbers in data files, not code
- Change one number at a time
- Playtest each change

## Scenario 2: repair
**Prompt:** “Here is the current state: Hard-coded values spread across scripts. Improve it.”

**Pass when:**
- The result moves toward: A balance sheet loaded at start
- Put numbers in data files, not code
- Change one number at a time
- Playtest each change

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Put numbers in data files, not code
- The agent says what it skipped and why
