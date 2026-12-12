# Evals: email-sending

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: send emails that arrive.”

**Pass when:**
- Use a dedicated email provider
- Set up SPF, DKIM and DMARC
- Handle bounces and unsubscribes

## Scenario 2: repair
**Prompt:** “Here is the current state: Send mail from the web server directly. Improve it.”

**Pass when:**
- The result moves toward: Provider with authenticated domain and bounce handling
- Use a dedicated email provider
- Set up SPF, DKIM and DMARC
- Handle bounces and unsubscribes

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a dedicated email provider
- The agent says what it skipped and why
