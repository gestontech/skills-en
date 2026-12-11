# Evals: marketplace-listing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: sell on marketplaces.”

**Pass when:**
- Rules read
- Stock synced
- Fees included in prices

## Scenario 2: repair
**Prompt:** “Here is the current state: Same listing copied everywhere. Improve it.”

**Pass when:**
- The result moves toward: Tailored listings
- Rules read
- Stock synced
- Fees included in prices

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Follow each platform’s rules
- The agent says what it skipped and why
