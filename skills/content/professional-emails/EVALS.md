# Evals: professional-emails

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: professional emails.”

**Pass when:**
- Put the request in the first lines
- Use a specific subject
- Keep it short

## Scenario 2: repair
**Prompt:** “Here is the current state: Subject: Hi, followed by five paragraphs. Improve it.”

**Pass when:**
- The result moves toward: Subject: Approval needed by Friday for the budget
- Put the request in the first lines
- Use a specific subject
- Keep it short

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Put the request in the first lines
- The agent says what it skipped and why
