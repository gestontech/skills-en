# Evals: security-policy

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: tell people how to report issues.”

**Pass when:**
- Add a SECURITY.md
- Say how to report a vulnerability privately
- State response times

## Scenario 2: repair
**Prompt:** “Here is the current state: Vulnerabilities reported in public issues. Improve it.”

**Pass when:**
- The result moves toward: SECURITY.md with a private contact and response times
- Add a SECURITY.md
- Say how to report a vulnerability privately
- State response times

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Add a SECURITY.md
- The agent says what it skipped and why
