# Evals: ruby-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle ruby errors.”

**Pass when:**
- No rescue Exception
- Retries capped
- Errors specific

## Scenario 2: repair
**Prompt:** “Here is the current state: rescue Exception. Improve it.”

**Pass when:**
- The result moves toward: rescue StandardError subclass
- No rescue Exception
- Retries capped
- Errors specific

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Rescue specific classes
- The agent says what it skipped and why
