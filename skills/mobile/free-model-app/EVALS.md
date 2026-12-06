# Evals: free-model-app

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: app with no fixed costs.”

**Pass when:**
- Clean install
- No useless permission
- Works offline

## Scenario 2: repair
**Prompt:** “Here is the current state: Sign-up wall on first launch. Improve it.”

**Pass when:**
- The result moves toward: Instant use, optional account
- Clean install
- No useless permission
- Works offline

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Local storage or a free tier
- The agent says what it skipped and why
