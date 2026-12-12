# Evals: xss-prevention

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: prevent cross-site scripting.”

**Pass when:**
- Escape output for its context
- Prefer frameworks that escape by default
- Avoid innerHTML with untrusted data

## Scenario 2: repair
**Prompt:** “Here is the current state: element.innerHTML = userComment. Improve it.”

**Pass when:**
- The result moves toward: element.textContent = userComment
- Escape output for its context
- Prefer frameworks that escape by default
- Avoid innerHTML with untrusted data

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Escape output for its context
- The agent says what it skipped and why
