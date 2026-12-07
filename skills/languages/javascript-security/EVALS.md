# Evals: javascript-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid javascript security traps.”

**Pass when:**
- No dynamic code execution
- No unsafe HTML
- Input validated

## Scenario 2: repair
**Prompt:** “Here is the current state: element.innerHTML = userText. Improve it.”

**Pass when:**
- The result moves toward: element.textContent = userText
- No dynamic code execution
- No unsafe HTML
- Input validated

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never use eval
- The agent says what it skipped and why
