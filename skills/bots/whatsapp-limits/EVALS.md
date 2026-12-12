# Evals: whatsapp-limits

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: respect WhatsApp rules.”

**Pass when:**
- Know the messaging tiers and quality ratings
- Reply within the allowed window
- Do not send unsolicited bulk messages

## Scenario 2: repair
**Prompt:** “Here is the current state: Blast thousands of messages on day one. Improve it.”

**Pass when:**
- The result moves toward: Start small, track quality, and scale gradually
- Know the messaging tiers and quality ratings
- Reply within the allowed window
- Do not send unsolicited bulk messages

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Know the messaging tiers and quality ratings
- The agent says what it skipped and why
