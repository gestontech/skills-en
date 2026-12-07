# Evals: kotlin-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a kotlin project.”

**Pass when:**
- Build reproducible
- Versions in one catalog
- Toolchain pinned

## Scenario 2: repair
**Prompt:** “Here is the current state: Versions scattered across modules. Improve it.”

**Pass when:**
- The result moves toward: A version catalog
- Build reproducible
- Versions in one catalog
- Toolchain pinned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Gradle with the Kotlin DSL
- The agent says what it skipped and why
