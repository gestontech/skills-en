# Evals: support-playbooks

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle common cases consistently.”

**Pass when:**
- Top issues covered
- Templates current
- Escalation clear

## Scenario 2: repair
**Prompt:** “Here is the current state: Every agent improvises. Improve it.”

**Pass when:**
- The result moves toward: Shared playbooks
- Top issues covered
- Templates current
- Escalation clear

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write playbooks for the top 10 issues
- The agent says what it skipped and why
