# Evals: secret-rotation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: rotate secrets.”

**Pass when:**
- Know where every secret is used
- Rotate on a schedule and after exposure
- Support two valid keys during the switch

## Scenario 2: repair
**Prompt:** “Here is the current state: The same key since the company started. Improve it.”

**Pass when:**
- The result moves toward: Quarterly rotation with overlap and automation
- Know where every secret is used
- Rotate on a schedule and after exposure
- Support two valid keys during the switch

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Know where every secret is used
- The agent says what it skipped and why
