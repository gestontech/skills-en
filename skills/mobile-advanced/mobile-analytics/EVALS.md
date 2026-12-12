# Evals: mobile-analytics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: measure app usage respectfully.”

**Pass when:**
- Collect only what you need
- Ask for consent where required
- Use anonymous identifiers

## Scenario 2: repair
**Prompt:** “Here is the current state: Send the advertising ID and contacts to the analytics tool. Improve it.”

**Pass when:**
- The result moves toward: A short event list with consent and no personal data
- Collect only what you need
- Ask for consent where required
- Use anonymous identifiers

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Collect only what you need
- The agent says what it skipped and why
