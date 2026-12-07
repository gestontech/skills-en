# Evals: threat-modeling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: think like an attacker early.”

**Pass when:**
- Diagram exists
- Top threats listed
- Mitigations assigned

## Scenario 2: repair
**Prompt:** “Here is the current state: Security review after launch. Improve it.”

**Pass when:**
- The result moves toward: Threat model before building
- Diagram exists
- Top threats listed
- Mitigations assigned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Draw the data flow
- The agent says what it skipped and why
