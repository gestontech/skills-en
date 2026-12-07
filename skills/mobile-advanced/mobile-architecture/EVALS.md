# Evals: mobile-architecture

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: structure a mobile codebase.”

**Pass when:**
- Layers separated
- Logic testable
- Modules independent

## Scenario 2: repair
**Prompt:** “Here is the current state: Network calls inside screens. Improve it.”

**Pass when:**
- The result moves toward: Repository layer
- Layers separated
- Logic testable
- Modules independent

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Separate UI, logic and data
- The agent says what it skipped and why
