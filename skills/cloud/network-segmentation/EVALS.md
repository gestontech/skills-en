# Evals: network-segmentation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: separate network zones.”

**Pass when:**
- Database not public
- Rules documented
- Denied traffic logged

## Scenario 2: repair
**Prompt:** “Here is the current state: Everything in one public network. Improve it.”

**Pass when:**
- The result moves toward: Public edge, private core
- Database not public
- Rules documented
- Denied traffic logged

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Put databases in private subnets
- The agent says what it skipped and why
