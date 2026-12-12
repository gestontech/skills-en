# Evals: javascript-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common JavaScript security traps.”

**Pass when:**
- Avoid innerHTML, eval and unsanitized input
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: el.innerHTML = userInput. Improve it.”

**Pass when:**
- The result moves toward: el.textContent = userInput
- Avoid innerHTML, eval and unsanitized input
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Avoid innerHTML, eval and unsanitized input
- The agent says what it skipped and why
