# Evals: i18n-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: prepare for many languages.”

**Pass when:**
- No hard-coded strings
- Layout tolerates long text
- Language switch works

## Scenario 2: repair
**Prompt:** “Here is the current state: “You have ” + n + “ items”. Improve it.”

**Pass when:**
- The result moves toward: A translatable message with a count
- No hard-coded strings
- Layout tolerates long text
- Language switch works

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Externalize all text
- The agent says what it skipped and why
