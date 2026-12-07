# Evals: cpp-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle c++ errors.”

**Pass when:**
- Resources released automatically
- Strategy consistent
- No leaks on error paths

## Scenario 2: repair
**Prompt:** “Here is the current state: Manual new and delete. Improve it.”

**Pass when:**
- The result moves toward: Smart pointers
- Resources released automatically
- Strategy consistent
- No leaks on error paths

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use RAII for every resource
- The agent says what it skipped and why
