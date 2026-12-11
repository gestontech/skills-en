# Evals: sensor-calibration

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: trust your measurements.”

**Pass when:**
- Reference used
- Dates logged
- Outliers flagged

## Scenario 2: repair
**Prompt:** “Here is the current state: Assume the datasheet is exact. Improve it.”

**Pass when:**
- The result moves toward: Calibrate
- Reference used
- Dates logged
- Outliers flagged

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Calibrate against a reference
- The agent says what it skipped and why
