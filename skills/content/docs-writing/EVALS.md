# Evals: docs-writing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: documentation people read.”

**Pass when:**
- Examples run
- Quick start under 5 minutes
- Pages dated

## Scenario 2: repair
**Prompt:** “Here is the current state: Wall of text with no examples. Improve it.”

**Pass when:**
- The result moves toward: Short steps with runnable code
- Examples run
- Quick start under 5 minutes
- Pages dated

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Task-based titles
- The agent says what it skipped and why
