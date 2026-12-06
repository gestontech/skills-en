# Evals: model-selection

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: pick the right model for the job.”

**Pass when:**
- Choice justified
- Cost tracked
- Fallback defined

## Scenario 2: repair
**Prompt:** “Here is the current state: Always the biggest model. Improve it.”

**Pass when:**
- The result moves toward: Small model for formatting, large for design
- Choice justified
- Cost tracked
- Fallback defined

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Small model for simple repetitive work
- The agent says what it skipped and why
