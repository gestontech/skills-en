# Evals: domain-modeling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: model the business, not the tables.”

**Pass when:**
- Terms match the business
- Rules centralized
- Experts consulted

## Scenario 2: repair
**Prompt:** “Here is the current state: Anemic objects with rules scattered. Improve it.”

**Pass when:**
- The result moves toward: Rules in the model
- Terms match the business
- Rules centralized
- Experts consulted

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the language of the domain
- The agent says what it skipped and why
