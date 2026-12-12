# Evals: decision-records

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: remember why you decided.”

**Pass when:**
- Write the decision and the date
- Record the options and the reasons
- Note who decided

## Scenario 2: repair
**Prompt:** “Here is the current state: Nobody remembers why we chose this. Improve it.”

**Pass when:**
- The result moves toward: A short ADR: options, choice, reasons
- Write the decision and the date
- Record the options and the reasons
- Note who decided

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write the decision and the date
- The agent says what it skipped and why
