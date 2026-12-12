# Evals: background-work-mobile

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: do background work correctly.”

**Pass when:**
- Use the system schedulers
- Batch and defer work
- Respect battery and data saver modes

## Scenario 2: repair
**Prompt:** “Here is the current state: A custom timer that runs constantly. Improve it.”

**Pass when:**
- The result moves toward: The platform job scheduler with constraints
- Use the system schedulers
- Batch and defer work
- Respect battery and data saver modes

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the system schedulers
- The agent says what it skipped and why
