# Evals: deserialization-safety

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle serialized data safely.”

**Pass when:**
- Untrusted objects rejected
- Schema validated
- Signed where needed

## Scenario 2: repair
**Prompt:** “Here is the current state: Deserialize user-supplied binary objects. Improve it.”

**Pass when:**
- The result moves toward: Parse JSON against a schema
- Untrusted objects rejected
- Schema validated
- Signed where needed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never deserialize untrusted objects
- The agent says what it skipped and why
