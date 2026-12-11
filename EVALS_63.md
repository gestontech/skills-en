# Evals: status-pages

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: communicate incidents publicly.”

**Pass when:**
- Page independent
- Updates timed
- Review published

## Scenario 2: repair
**Prompt:** “Here is the current state: Silence during an outage. Improve it.”

**Pass when:**
- The result moves toward: Honest updates
- Page independent
- Updates timed
- Review published

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Host the page outside your main infrastructure
- The agent says what it skipped and why
