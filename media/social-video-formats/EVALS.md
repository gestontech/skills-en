# Evals: social-video-formats

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: right format per platform.”

**Pass when:**
- Aspect ratios correct
- Captions present
- First second strong

## Scenario 2: repair
**Prompt:** “Here is the current state: One horizontal export everywhere. Improve it.”

**Pass when:**
- The result moves toward: Platform versions
- Aspect ratios correct
- Captions present
- First second strong

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use vertical for short-form feeds
- The agent says what it skipped and why
