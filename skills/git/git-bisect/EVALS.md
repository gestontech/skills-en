# Evals: git-bisect

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: find the commit that broke it.”

**Pass when:**
- Good and bad commits known
- Check script exits 0 or 1
- Cause explained

## Scenario 2: repair
**Prompt:** “Here is the current state: Read fifty commits by eye. Improve it.”

**Pass when:**
- The result moves toward: Binary search in six steps
- Good and bad commits known
- Check script exits 0 or 1
- Cause explained

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define a good and a bad commit
- The agent says what it skipped and why
