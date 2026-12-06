# Evals: csrf-protection

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: prevent cross-site request forgery.”

**Pass when:**
- Token verified
- SameSite on
- Tested from another site

## Scenario 2: repair
**Prompt:** “Here is the current state: Deletion by a simple link. Improve it.”

**Pass when:**
- The result moves toward: Deletion by POST with token
- Token verified
- SameSite on
- Tested from another site

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Anti-CSRF token on forms
- The agent says what it skipped and why
