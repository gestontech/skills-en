# Evals: release-tagging

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: tag releases clearly.”

**Pass when:**
- Tag every release with an annotated tag
- Use semantic version numbers
- Tag the exact commit that shipped

## Scenario 2: repair
**Prompt:** “Here is the current state: Ship from a branch with no tag. Improve it.”

**Pass when:**
- The result moves toward: git tag -a v1.3.0 and release notes
- Tag every release with an annotated tag
- Use semantic version numbers
- Tag the exact commit that shipped

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Tag every release with an annotated tag
- The agent says what it skipped and why
