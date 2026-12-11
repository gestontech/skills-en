# Evals: mqtt-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: messaging for devices.”

**Pass when:**
- Topics documented
- QoS chosen
- Broker secured

## Scenario 2: repair
**Prompt:** “Here is the current state: Everything on one topic. Improve it.”

**Pass when:**
- The result moves toward: Hierarchy
- Topics documented
- QoS chosen
- Broker secured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Choose topics hierarchically
- The agent says what it skipped and why
