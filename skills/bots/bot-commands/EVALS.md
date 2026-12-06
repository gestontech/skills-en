# Evals: bot-commands

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: clear commands.”

**Pass when:**
- Commands listed in help
- Typos tolerated
- No ambiguity

## Scenario 2: repair
**Prompt:** “Here is the current state: “/cmd1”. Improve it.”

**Pass when:**
- The result moves toward: “menu”
- Commands listed in help
- Typos tolerated
- No ambiguity

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Simple words: help, menu, contact
- The agent says what it skipped and why
