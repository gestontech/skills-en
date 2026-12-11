# Evals: hexagonal-architecture

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: isolate core logic.”

**Pass when:**
- Core has no framework imports
- Ports documented
- Core tested alone

## Scenario 2: repair
**Prompt:** “Here is the current state: Database calls inside business logic. Improve it.”

**Pass when:**
- The result moves toward: Ports and adapters
- Core has no framework imports
- Ports documented
- Core tested alone

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep the core free of frameworks
- The agent says what it skipped and why
