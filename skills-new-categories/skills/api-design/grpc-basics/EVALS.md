# Evals: grpc-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use grpc well.”

**Pass when:**
- Protos versioned
- Deadlines set
- Compatibility tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Reuse a removed field number. Improve it.”

**Pass when:**
- The result moves toward: Reserve it
- Protos versioned
- Deadlines set
- Compatibility tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define services in proto files
- The agent says what it skipped and why
