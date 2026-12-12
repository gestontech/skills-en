# Evals: code-owners

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: route reviews to the right people.”

**Pass when:**
- Create a CODEOWNERS file
- Map paths to teams
- Require owner review on sensitive paths

## Scenario 2: repair
**Prompt:** “Here is the current state: Everyone reviews everything and no one is responsible. Improve it.”

**Pass when:**
- The result moves toward: /payments/ owned by the payments team
- Create a CODEOWNERS file
- Map paths to teams
- Require owner review on sensitive paths

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Create a CODEOWNERS file
- The agent says what it skipped and why
