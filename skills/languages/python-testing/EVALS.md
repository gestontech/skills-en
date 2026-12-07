# Evals: python-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test python code with pytest.”

**Pass when:**
- Tests isolated
- Fixtures small
- Branch coverage measured

## Scenario 2: repair
**Prompt:** “Here is the current state: Tests that write into the repo folder. Improve it.”

**Pass when:**
- The result moves toward: Write into tmp_path
- Tests isolated
- Fixtures small
- Branch coverage measured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use plain assert statements
- The agent says what it skipped and why
