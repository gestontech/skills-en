# Evals: fsharp-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up an f# project.”

**Pass when:**
- SDK pinned
- Order intentional
- Warnings strict

## Scenario 2: repair
**Prompt:** “Here is the current state: Everything in one file. Improve it.”

**Pass when:**
- The result moves toward: Modules per feature
- SDK pinned
- Order intentional
- Warnings strict

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pin the SDK with global.json
- The agent says what it skipped and why
