# Evals: empty-states

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle empty, loading and error screens.”

**Pass when:**
- Design empty, loading and error states for every screen
- Say what happened and what to do next
- Offer one clear action

## Scenario 2: repair
**Prompt:** “Here is the current state: A blank white page when the list is empty. Improve it.”

**Pass when:**
- The result moves toward: You have no projects yet. Create your first one.
- Design empty, loading and error states for every screen
- Say what happened and what to do next
- Offer one clear action

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Design empty, loading and error states for every screen
- The agent says what it skipped and why
