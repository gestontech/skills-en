# Evals: streaming-responses

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: stream answers smoothly.”

**Pass when:**
- First text under 1 second
- Stop works
- Reconnect handled

## Scenario 2: repair
**Prompt:** “Here is the current state: Wait for the full answer. Improve it.”

**Pass when:**
- The result moves toward: Stream words as they come
- First text under 1 second
- Stop works
- Reconnect handled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Stream tokens as they arrive
- The agent says what it skipped and why
