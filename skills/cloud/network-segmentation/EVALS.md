# Evals: network-segmentation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: separate network zones.”

**Pass when:**
- Separate public, application and data zones
- Allow only needed traffic between them
- Keep databases private

## Scenario 2: repair
**Prompt:** “Here is the current state: Every server reachable from the internet. Improve it.”

**Pass when:**
- The result moves toward: Database in a private subnet reachable only by the app
- Separate public, application and data zones
- Allow only needed traffic between them
- Keep databases private

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Separate public, application and data zones
- The agent says what it skipped and why
