# Evals: release-tagging

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: tag releases clearly.”

**Pass when:**
- Tags annotated
- Versions semantic
- Published tags immutable

## Scenario 2: repair
**Prompt:** “Here is the current state: Move a tag after release. Improve it.”

**Pass when:**
- The result moves toward: Publish a new patch version
- Tags annotated
- Versions semantic
- Published tags immutable

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Tag every release
- The agent says what it skipped and why
