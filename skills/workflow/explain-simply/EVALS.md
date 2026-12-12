# Evals: explain-simply

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: restate what was just said in plain language with the missing context.”

**Pass when:**
- Restate the last message in plain words
- Add the context that was missing
- Use one concrete example

## Scenario 2: repair
**Prompt:** “Here is the current state: Repeat the same jargon more slowly. Improve it.”

**Pass when:**
- The result moves toward: Say it in two plain sentences plus a small example
- Restate the last message in plain words
- Add the context that was missing
- Use one concrete example

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Restate the last message in plain words
- The agent says what it skipped and why
