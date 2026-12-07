# Evals: pascal-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a pascal or delphi project.”

**Pass when:**
- Compiler pinned
- Units small
- Forms thin

## Scenario 2: repair
**Prompt:** “Here is the current state: Business logic inside form events. Improve it.”

**Pass when:**
- The result moves toward: Separate units
- Compiler pinned
- Units small
- Forms thin

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pin the compiler version
- The agent says what it skipped and why
