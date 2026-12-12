# Evals: mobile-architecture

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: structure a mobile codebase.”

**Pass when:**
- Separate UI, domain and data layers
- Keep business logic out of screens
- Use dependency injection

## Scenario 2: repair
**Prompt:** “Here is the current state: Network calls written inside the screen code. Improve it.”

**Pass when:**
- The result moves toward: A view model that uses a repository
- Separate UI, domain and data layers
- Keep business logic out of screens
- Use dependency injection

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Separate UI, domain and data layers
- The agent says what it skipped and why
