# Evals: output-validation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: trust but verify model output.”

**Pass when:**
- Ask for structured output
- Validate it against a schema
- Retry or fall back on invalid output

## Scenario 2: repair
**Prompt:** “Here is the current state: JSON.parse on whatever came back. Improve it.”

**Pass when:**
- The result moves toward: Schema validation with a repair retry
- Ask for structured output
- Validate it against a schema
- Retry or fall back on invalid output

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask for structured output
- The agent says what it skipped and why
