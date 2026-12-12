# Evals: releases

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: published versions.”

**Pass when:**
- Tag each release with a version
- Write notes people can scan
- Attach built files

## Scenario 2: repair
**Prompt:** “Here is the current state: Only a latest zip with no notes. Improve it.”

**Pass when:**
- The result moves toward: v1.2.0 with notes, assets and a changelog link
- Tag each release with a version
- Write notes people can scan
- Attach built files

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Tag each release with a version
- The agent says what it skipped and why
