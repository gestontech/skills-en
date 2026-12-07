# Evals: dart-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep dart consistent.”

**Pass when:**
- Format enforced
- Analyzer clean
- Lints configured

## Scenario 2: repair
**Prompt:** “Here is the current state: Ignoring analyzer output. Improve it.”

**Pass when:**
- The result moves toward: Fix the findings
- Format enforced
- Analyzer clean
- Lints configured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Run dart format
- The agent says what it skipped and why
