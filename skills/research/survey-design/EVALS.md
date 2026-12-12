# Evals: survey-design

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: ask better survey questions.”

**Pass when:**
- Define what decision the survey informs
- Ask one thing per question
- Use neutral wording

## Scenario 2: repair
**Prompt:** “Here is the current state: Do you agree that our excellent service is fast?. Improve it.”

**Pass when:**
- The result moves toward: How would you rate the speed of our service?
- Define what decision the survey informs
- Ask one thing per question
- Use neutral wording

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define what decision the survey informs
- The agent says what it skipped and why
