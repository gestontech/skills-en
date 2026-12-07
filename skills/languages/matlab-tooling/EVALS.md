# Evals: matlab-tooling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep matlab tidy.”

**Pass when:**
- Analyzer clean
- Release noted
- Generated files ignored

## Scenario 2: repair
**Prompt:** “Here is the current state: Commit autosave files. Improve it.”

**Pass when:**
- The result moves toward: Ignore them
- Analyzer clean
- Release noted
- Generated files ignored

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Run the Code Analyzer
- The agent says what it skipped and why
