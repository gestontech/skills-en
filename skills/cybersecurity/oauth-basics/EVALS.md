# Evals: oauth-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: sign-in with oauth safely.”

**Pass when:**
- PKCE used
- State checked
- Scopes minimal

## Scenario 2: repair
**Prompt:** “Here is the current state: Implicit flow in a single-page app. Improve it.”

**Pass when:**
- The result moves toward: Code flow with PKCE
- PKCE used
- State checked
- Scopes minimal

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the authorization code flow with PKCE
- The agent says what it skipped and why
