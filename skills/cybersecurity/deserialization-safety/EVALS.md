# Evals: deserialization-safety

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle serialized data safely.”

**Pass when:**
- Never deserialize untrusted data with native object formats
- Prefer plain data formats like JSON
- Validate against a schema

## Scenario 2: repair
**Prompt:** “Here is the current state: pickle.loads on a request body. Improve it.”

**Pass when:**
- The result moves toward: json.loads then schema validation
- Never deserialize untrusted data with native object formats
- Prefer plain data formats like JSON
- Validate against a schema

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never deserialize untrusted data with native object formats
- The agent says what it skipped and why
