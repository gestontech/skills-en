# Evals: conversation-ui

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: chat interfaces that work.”

**Pass when:**
- Show that the assistant is working
- Stream the answer
- Let users stop, retry and give feedback

## Scenario 2: repair
**Prompt:** “Here is the current state: A frozen screen for 20 seconds. Improve it.”

**Pass when:**
- The result moves toward: A typing indicator and a stop button
- Show that the assistant is working
- Stream the answer
- Let users stop, retry and give feedback

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Show that the assistant is working
- The agent says what it skipped and why
