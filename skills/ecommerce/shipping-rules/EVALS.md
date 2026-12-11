# Evals: shipping-rules

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: clear shipping.”

**Pass when:**
- Estimates shown
- Tracking sent
- Thresholds communicated

## Scenario 2: repair
**Prompt:** “Here is the current state: Surprise fees at the last step. Improve it.”

**Pass when:**
- The result moves toward: Upfront costs
- Estimates shown
- Tracking sent
- Thresholds communicated

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Offer a few simple options
- The agent says what it skipped and why
