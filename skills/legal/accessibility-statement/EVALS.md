# Evals: accessibility-statement

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: publish an accessibility statement.”

**Pass when:**
- State the standard you aim for
- List known limitations
- Give a contact for problems

## Scenario 2: repair
**Prompt:** “Here is the current state: No statement and no contact. Improve it.”

**Pass when:**
- The result moves toward: A page with the target, gaps and an email
- State the standard you aim for
- List known limitations
- Give a contact for problems

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: State the standard you aim for
- The agent says what it skipped and why
