# Evals: state-management

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep state simple.”

**Pass when:**
- Keep state close to where it is used
- Derive values instead of storing them
- Use one source of truth

## Scenario 2: repair
**Prompt:** “Here is the current state: The same data copied into five places. Improve it.”

**Pass when:**
- The result moves toward: State lifted to the nearest common parent
- Keep state close to where it is used
- Derive values instead of storing them
- Use one source of truth

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep state close to where it is used
- The agent says what it skipped and why
