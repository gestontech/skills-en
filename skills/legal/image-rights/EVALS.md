# Evals: image-rights

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use images legally.”

**Pass when:**
- Use your own images or properly licensed ones
- Keep proof of the license
- Credit when required

## Scenario 2: repair
**Prompt:** “Here is the current state: Download any image from a search. Improve it.”

**Pass when:**
- The result moves toward: A stock image with a license receipt
- Use your own images or properly licensed ones
- Keep proof of the license
- Credit when required

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use your own images or properly licensed ones
- The agent says what it skipped and why
