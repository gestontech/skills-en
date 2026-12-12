# Evals: git-bisect

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: find the commit that broke it.”

**Pass when:**
- Find one known good and one bad commit
- Automate the check with a script
- Let bisect narrow the range

## Scenario 2: repair
**Prompt:** “Here is the current state: Read through two hundred commits by eye. Improve it.”

**Pass when:**
- The result moves toward: git bisect run ./check.sh finds the commit
- Find one known good and one bad commit
- Automate the check with a script
- Let bisect narrow the range

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Find one known good and one bad commit
- The agent says what it skipped and why
