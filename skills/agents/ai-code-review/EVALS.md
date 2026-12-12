# Evals: ai-code-review

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: review generated code.”

**Pass when:**
- Read generated code as if a stranger wrote it
- Check it against the request and the standards
- Run it, do not just read it

## Scenario 2: repair
**Prompt:** “Here is the current state: Merge because it compiles. Improve it.”

**Pass when:**
- The result moves toward: Run tests, verify each import exists, then approve
- Read generated code as if a stranger wrote it
- Check it against the request and the standards
- Run it, do not just read it

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Read generated code as if a stranger wrote it
- The agent says what it skipped and why
