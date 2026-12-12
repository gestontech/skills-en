# Evals: lazy-loading

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: load only what is needed.”

**Pass when:**
- Load below-the-fold content later
- Load code for a screen only when it opens
- Show placeholders to avoid layout jumps

## Scenario 2: repair
**Prompt:** “Here is the current state: Load every image and script up front. Improve it.”

**Pass when:**
- The result moves toward: loading="lazy" on images below the fold
- Load below-the-fold content later
- Load code for a screen only when it opens
- Show placeholders to avoid layout jumps

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Load below-the-fold content later
- The agent says what it skipped and why
