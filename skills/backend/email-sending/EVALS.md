# Evals: email-sending

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: send emails that arrive.”

**Pass when:**
- Authentication records set
- Bounces handled
- Unsubscribe works

## Scenario 2: repair
**Prompt:** “Here is the current state: Send from a personal mailbox. Improve it.”

**Pass when:**
- The result moves toward: Verified domain with a provider
- Authentication records set
- Bounces handled
- Unsubscribe works

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a transactional provider
- The agent says what it skipped and why
