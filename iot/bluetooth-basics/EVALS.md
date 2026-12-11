# Evals: bluetooth-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: reliable bluetooth low energy.”

**Pass when:**
- Reconnect works
- Services documented
- Pairing secured

## Scenario 2: repair
**Prompt:** “Here is the current state: Assume the link never drops. Improve it.”

**Pass when:**
- The result moves toward: Handle disconnects
- Reconnect works
- Services documented
- Pairing secured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Design a small service and characteristic set
- The agent says what it skipped and why
