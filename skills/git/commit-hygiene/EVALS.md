# Evals: commit-hygiene

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: commits others can read.”

**Pass when:**
- History readable
- No stray files
- No secrets

## Scenario 2: repair
**Prompt:** “Here is the current state: “fix stuff”. Improve it.”

**Pass when:**
- The result moves toward: “Prevent double charge on retry”
- History readable
- No stray files
- No secrets

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One logical change per commit
- The agent says what it skipped and why
