# Evals: naming

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: names that speak.”

**Pass when:**
- Name things by what they mean
- Use the same word for the same concept
- Avoid abbreviations nobody knows

## Scenario 2: repair
**Prompt:** “Here is the current state: data2, tmp, doStuff. Improve it.”

**Pass when:**
- The result moves toward: invoiceTotal, isPaid, sendReminder
- Name things by what they mean
- Use the same word for the same concept
- Avoid abbreviations nobody knows

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Name things by what they mean
- The agent says what it skipped and why
