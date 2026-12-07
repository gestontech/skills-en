# Evals: typescript-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage typescript dependencies.”

**Pass when:**
- Types match runtime versions
- Compiler pinned
- No orphan type packages

## Scenario 2: repair
**Prompt:** “Here is the current state: Mismatched @types versions. Improve it.”

**Pass when:**
- The result moves toward: Aligned versions
- Types match runtime versions
- Compiler pinned
- No orphan type packages

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Install type packages only when needed
- The agent says what it skipped and why
