# Evals: oauth-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: sign-in with OAuth safely.”

**Pass when:**
- Use the authorization code flow with PKCE
- Validate state and redirect URIs
- Request minimal scopes

## Scenario 2: repair
**Prompt:** “Here is the current state: Implicit flow with tokens in the address bar. Improve it.”

**Pass when:**
- The result moves toward: Code flow, PKCE and exact redirect URIs
- Use the authorization code flow with PKCE
- Validate state and redirect URIs
- Request minimal scopes

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the authorization code flow with PKCE
- The agent says what it skipped and why
