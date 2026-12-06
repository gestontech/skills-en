# Evals: icons

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use consistent icons.”

**Pass when:**
- Icons share one style
- Touch target of 44 px
- Label present

## Scenario 2: repair
**Prompt:** “Here is the current state: Emojis mixed with icons. Improve it.”

**Pass when:**
- The result moves toward: One thin-stroke icon set
- Icons share one style
- Touch target of 44 px
- Label present

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One icon library
- The agent says what it skipped and why
