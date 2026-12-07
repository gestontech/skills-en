# Evals: elixir-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up an elixir project.”

**Pass when:**
- Lock committed
- Formatter configured
- Contexts clear

## Scenario 2: repair
**Prompt:** “Here is the current state: One module with everything. Improve it.”

**Pass when:**
- The result moves toward: Contexts
- Lock committed
- Formatter configured
- Contexts clear

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Create with mix
- The agent says what it skipped and why
