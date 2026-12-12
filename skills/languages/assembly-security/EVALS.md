# Evals: assembly-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common Assembly security traps.”

**Pass when:**
- Check every buffer bound and avoid executable stacks
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: copying with no length check. Improve it.”

**Pass when:**
- The result moves toward: a bounded copy loop
- Check every buffer bound and avoid executable stacks
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check every buffer bound and avoid executable stacks
- The agent says what it skipped and why
