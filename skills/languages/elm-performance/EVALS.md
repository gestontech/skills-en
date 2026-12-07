# Evals: elm-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep elm views fast.”

**Pass when:**
- Lazy views used
- Keys set
- Profile reviewed

## Scenario 2: repair
**Prompt:** “Here is the current state: Re-render a long list on every update. Improve it.”

**Pass when:**
- The result moves toward: Keyed lazy list
- Lazy views used
- Keys set
- Profile reviewed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Html.Lazy
- The agent says what it skipped and why
