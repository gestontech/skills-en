# Evals: code-review-etiquette

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: review kindly and usefully.”

**Pass when:**
- Review the code, not the person
- Explain the reason behind each comment
- Mark what is optional

## Scenario 2: repair
**Prompt:** “Here is the current state: This is wrong. Improve it.”

**Pass when:**
- The result moves toward: Consider extracting this, because it repeats in two places
- Review the code, not the person
- Explain the reason behind each comment
- Mark what is optional

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Review the code, not the person
- The agent says what it skipped and why
