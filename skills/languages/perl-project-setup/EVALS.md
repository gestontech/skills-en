# Evals: perl-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a perl project.”

**Pass when:**
- Strict on
- Dependencies declared
- Modules organized

## Scenario 2: repair
**Prompt:** “Here is the current state: Global CPAN installs. Improve it.”

**Pass when:**
- The result moves toward: cpanfile with local lib
- Strict on
- Dependencies declared
- Modules organized

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Enable strict and warnings
- The agent says what it skipped and why
