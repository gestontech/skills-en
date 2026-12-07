# Evals: image-optimization

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: ship light images.”

**Pass when:**
- No image over 200 KB on mobile
- Dimensions set
- Layout does not jump

## Scenario 2: repair
**Prompt:** “Here is the current state: One 4000 px image everywhere. Improve it.”

**Pass when:**
- The result moves toward: Three sizes with lazy loading
- No image over 200 KB on mobile
- Dimensions set
- Layout does not jump

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Serve modern formats
- The agent says what it skipped and why
