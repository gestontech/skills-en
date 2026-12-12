# Evals: task-breaking

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: break big tasks into small ones.”

**Pass when:**
- Split work into steps under two hours
- Start with a clear first action
- Define what done means

## Scenario 2: repair
**Prompt:** “Here is the current state: Build the website. Improve it.”

**Pass when:**
- The result moves toward: Draft the home page text, 60 minutes
- Split work into steps under two hours
- Start with a clear first action
- Define what done means

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Split work into steps under two hours
- The agent says what it skipped and why
