# Evals: whatsapp-bot

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: autonomous bot on its own number.”

**Pass when:**
- Use the official API or a compliant provider
- Get opt-in before messaging
- Use approved templates outside the session window

## Scenario 2: repair
**Prompt:** “Here is the current state: Message a purchased list of numbers. Improve it.”

**Pass when:**
- The result moves toward: Opt-in users only, approved templates, easy stop
- Use the official API or a compliant provider
- Get opt-in before messaging
- Use approved templates outside the session window

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use the official API or a compliant provider
- The agent says what it skipped and why
