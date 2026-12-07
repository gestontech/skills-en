# Evals: code-owners

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: route reviews to the right people.”

**Pass when:**
- File present
- Teams listed
- No orphan paths

## Scenario 2: repair
**Prompt:** “Here is the current state: Everything reviewed by one person. Improve it.”

**Pass when:**
- The result moves toward: Each area has an owning team
- File present
- Teams listed
- No orphan paths

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Add a CODEOWNERS file
- The agent says what it skipped and why
