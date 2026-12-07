# Evals: cookie-consent

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle cookie consent.”

**Pass when:**
- Reject button equal to accept
- Choice stored
- Essential cookies only before consent

## Scenario 2: repair
**Prompt:** “Here is the current state: Pre-ticked consent boxes. Improve it.”

**Pass when:**
- The result moves toward: Opt-in choices
- Reject button equal to accept
- Choice stored
- Essential cookies only before consent

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask before non-essential cookies
- The agent says what it skipped and why
