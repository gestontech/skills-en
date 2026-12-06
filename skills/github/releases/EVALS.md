# Evals: releases

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: published versions.”

**Pass when:**
- Version tagged
- Notes written
- Archive attached

## Scenario 2: repair
**Prompt:** “Here is the current state: No release. Improve it.”

**Pass when:**
- The result moves toward: v1.0.0 with notes
- Version tagged
- Notes written
- Archive attached

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Versions as major.minor.patch
- The agent says what it skipped and why
