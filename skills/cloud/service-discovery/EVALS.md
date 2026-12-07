# Evals: service-discovery

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: let services find each other.”

**Pass when:**
- No hard-coded addresses
- Failures handled
- Names documented

## Scenario 2: repair
**Prompt:** “Here is the current state: IP addresses in config files. Improve it.”

**Pass when:**
- The result moves toward: Service names
- No hard-coded addresses
- Failures handled
- Names documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use names, not IP addresses
- The agent says what it skipped and why
