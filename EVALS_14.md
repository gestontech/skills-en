# Evals: core-web-vitals

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: meet the page experience metrics.”

**Pass when:**
- Field data checked
- Layout stable
- Images sized

## Scenario 2: repair
**Prompt:** “Here is the current state: Hero image with no dimensions. Improve it.”

**Pass when:**
- The result moves toward: Reserved space
- Field data checked
- Layout stable
- Images sized

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep largest content paint under 2.5 s
- The agent says what it skipped and why
