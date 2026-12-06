# Evals: bot-errors

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle outages.”

**Pass when:**
- Outage simulated
- Message is clear
- Alert received

## Scenario 2: repair
**Prompt:** “Here is the current state: Total silence. Improve it.”

**Pass when:**
- The result moves toward: “Small hiccup, try again in a moment”
- Outage simulated
- Message is clear
- Alert received

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Human error message
- The agent says what it skipped and why
