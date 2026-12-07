# Evals: r-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep r code tidy.”

**Pass when:**
- Lintr clean
- Style applied
- CI checks

## Scenario 2: repair
**Prompt:** “Here is the current state: Mixed naming styles. Improve it.”

**Pass when:**
- The result moves toward: Snake case consistently
- Lintr clean
- Style applied
- CI checks

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Follow the tidyverse style guide
- The agent says what it skipped and why
