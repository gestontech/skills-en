# Evals: xss-prevention

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: prevent cross-site scripting.”

**Pass when:**
- No raw insertion
- CSP active
- Tested with a script tag

## Scenario 2: repair
**Prompt:** “Here is the current state: innerHTML = comment. Improve it.”

**Pass when:**
- The result moves toward: textContent = comment
- No raw insertion
- CSP active
- Tested with a script tag

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Escape everything displayed
- The agent says what it skipped and why
