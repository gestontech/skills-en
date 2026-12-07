# Evals: powershell-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep powershell consistent.”

**Pass when:**
- Analyzer clean
- Names full
- Style consistent

## Scenario 2: repair
**Prompt:** “Here is the current state: Aliases in shared scripts. Improve it.”

**Pass when:**
- The result moves toward: Full cmdlet names
- Analyzer clean
- Names full
- Style consistent

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Run PSScriptAnalyzer
- The agent says what it skipped and why
