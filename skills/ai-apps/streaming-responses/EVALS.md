# Evals: streaming-responses

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: stream answers smoothly.”

**Pass when:**
- Stream tokens as they arrive
- Handle partial output safely
- Support cancel and reconnect

## Scenario 2: repair
**Prompt:** “Here is the current state: Wait for the full answer before showing anything. Improve it.”

**Pass when:**
- The result moves toward: Server-sent events with cancel
- Stream tokens as they arrive
- Handle partial output safely
- Support cancel and reconnect

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Stream tokens as they arrive
- The agent says what it skipped and why
