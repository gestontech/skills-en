# Evals: csharp-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep c# consistent.”

**Pass when:**
- Format enforced
- Analyzers on
- CI strict

## Scenario 2: repair
**Prompt:** “Here is the current state: Warnings ignored. Improve it.”

**Pass when:**
- The result moves toward: Warnings as errors
- Format enforced
- Analyzers on
- CI strict

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use editorconfig
- The agent says what it skipped and why
