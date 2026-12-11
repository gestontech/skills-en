# Evals: ecommerce-seo

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: optimize shop pages.”

**Pass when:**
- No duplicate copy
- Markup valid
- Variants handled

## Scenario 2: repair
**Prompt:** “Here is the current state: Manufacturer text copied. Improve it.”

**Pass when:**
- The result moves toward: Original descriptions
- No duplicate copy
- Markup valid
- Variants handled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Unique descriptions per product
- The agent says what it skipped and why
