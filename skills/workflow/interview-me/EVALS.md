# Evals: interview-me

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: methodical interview about a project or idea, one question at a time, until everything is clear.”

**Pass when:**
- Ask one question at a time
- Offer a recommended answer with each question
- Follow the answers instead of a fixed script

## Scenario 2: repair
**Prompt:** “Here is the current state: Ask twelve questions in one message. Improve it.”

**Pass when:**
- The result moves toward: One question, one suggested answer, then the next
- Ask one question at a time
- Offer a recommended answer with each question
- Follow the answers instead of a fixed script

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask one question at a time
- The agent says what it skipped and why
