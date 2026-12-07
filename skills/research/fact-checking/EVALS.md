# Evals: fact-checking

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: verify before you trust.”

**Pass when:**
- Primary source found
- Date checked
- Conflicts noted

## Scenario 2: repair
**Prompt:** “Here is the current state: Share a screenshot as proof. Improve it.”

**Pass when:**
- The result moves toward: Link the original document
- Primary source found
- Date checked
- Conflicts noted

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Find the original source
- The agent says what it skipped and why
