# Evals: prompt-evals

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test your prompts and skills.”

**Pass when:**
- Scenarios stored in the repo
- Criteria measurable
- Results recorded

## Scenario 2: repair
**Prompt:** “Here is the current state: “It seems better”. Improve it.”

**Pass when:**
- The result moves toward: Pass rate rose from 3 of 5 to 5 of 5
- Scenarios stored in the repo
- Criteria measurable
- Results recorded

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write 5 scenarios per skill
- The agent says what it skipped and why
