# Evals: r-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid r security traps.”

**Pass when:**
- Secrets outside scripts
- Input validated
- No dynamic evaluation

## Scenario 2: repair
**Prompt:** “Here is the current state: eval(parse(text = input)). Improve it.”

**Pass when:**
- The result moves toward: A lookup table
- Secrets outside scripts
- Input validated
- No dynamic evaluation

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep secrets in environment files
- The agent says what it skipped and why
