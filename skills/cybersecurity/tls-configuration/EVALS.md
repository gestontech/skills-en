# Evals: tls-configuration

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: configure TLS correctly.”

**Pass when:**
- Use TLS 1.2 or 1.3 only
- Use strong cipher suites
- Automate certificate renewal

## Scenario 2: repair
**Prompt:** “Here is the current state: Allow old protocols and expired certificates. Improve it.”

**Pass when:**
- The result moves toward: TLS 1.3 with automatic certificate renewal
- Use TLS 1.2 or 1.3 only
- Use strong cipher suites
- Automate certificate renewal

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use TLS 1.2 or 1.3 only
- The agent says what it skipped and why
