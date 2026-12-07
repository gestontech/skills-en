# Evals: scala-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a scala project.”

**Pass when:**
- Build reproducible
- Versions pinned
- Warnings enforced

## Scenario 2: repair
**Prompt:** “Here is the current state: Different Scala versions per module. Improve it.”

**Pass when:**
- The result moves toward: One pinned Scala version
- Build reproducible
- Versions pinned
- Warnings enforced

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use sbt or Scala CLI with a pinned build version
- The agent says what it skipped and why
