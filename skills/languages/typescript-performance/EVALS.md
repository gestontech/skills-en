# Evals: typescript-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep builds and types fast.”

**Pass when:**
- Build time tracked
- Incremental on
- No type that takes seconds to resolve

## Scenario 2: repair
**Prompt:** “Here is the current state: Giant recursive type. Improve it.”

**Pass when:**
- The result moves toward: Simpler explicit types
- Build time tracked
- Incremental on
- No type that takes seconds to resolve

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use incremental builds
- The agent says what it skipped and why
