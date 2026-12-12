# Evals: contact-page

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a contact page that works.”

**Pass when:**
- Offer one obvious way to reach you first
- Keep the form to name, email and message
- Confirm that the message was sent

## Scenario 2: repair
**Prompt:** “Here is the current state: A form with ten required fields and no confirmation. Improve it.”

**Pass when:**
- The result moves toward: Three fields, a thank-you message and a reply time
- Offer one obvious way to reach you first
- Keep the form to name, email and message
- Confirm that the message was sent

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Offer one obvious way to reach you first
- The agent says what it skipped and why
