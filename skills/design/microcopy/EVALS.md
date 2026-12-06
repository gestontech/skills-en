# Evals: microcopy

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: short interface text that guides.”

**Pass when:**
- Buttons use verbs
- Errors are actionable
- Terms are consistent

## Scenario 2: repair
**Prompt:** “Here is the current state: Button “OK”. Improve it.”

**Pass when:**
- The result moves toward: Button “Save changes”
- Buttons use verbs
- Errors are actionable
- Terms are consistent

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Verb on every button
- The agent says what it skipped and why
