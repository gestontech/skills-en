# Evals: contact-page

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a contact page that works.”

**Pass when:**
- Contact visible without searching
- Confirmation after sending
- Tested on a phone

## Scenario 2: repair
**Prompt:** “Here is the current state: Form with 12 fields. Improve it.”

**Pass when:**
- The result moves toward: Name, email, message
- Contact visible without searching
- Confirmation after sending
- Tested on a phone

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: WhatsApp and email in one tap
- The agent says what it skipped and why
