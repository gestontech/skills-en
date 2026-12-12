# Evals: error-pages-ui

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: failure screens that help.”

**Pass when:**
- Say what went wrong in human words
- Offer a way forward
- Keep the layout and navigation

## Scenario 2: repair
**Prompt:** “Here is the current state: An uncaught exception and a white screen. Improve it.”

**Pass when:**
- The result moves toward: Message, retry button and a link home
- Say what went wrong in human words
- Offer a way forward
- Keep the layout and navigation

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Say what went wrong in human words
- The agent says what it skipped and why
