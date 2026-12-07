# Evals: go-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage go dependencies.”

**Pass when:**
- Tidy clean
- Vulnerability scan passes
- Tools pinned

## Scenario 2: repair
**Prompt:** “Here is the current state: Copy code instead of importing. Improve it.”

**Pass when:**
- The result moves toward: Import a maintained module
- Tidy clean
- Vulnerability scan passes
- Tools pinned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Run go mod tidy
- The agent says what it skipped and why
