# Evals: pricing-page

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a clear pricing page.”

**Pass when:**
- Comparison readable on mobile
- One button per plan
- Guarantee or trial mentioned

## Scenario 2: repair
**Prompt:** “Here is the current state: “Contact us for pricing”. Improve it.”

**Pass when:**
- The result moves toward: “$19 per month, cancel anytime”
- Comparison readable on mobile
- One button per plan
- Guarantee or trial mentioned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Three plans at most
- The agent says what it skipped and why
