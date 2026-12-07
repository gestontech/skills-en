# Evals: etl-vs-elt

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: choose where to transform.”

**Pass when:**
- Raw copy kept
- Transform versioned
- Choice written

## Scenario 2: repair
**Prompt:** “Here is the current state: Transform before storing and lose the original. Improve it.”

**Pass when:**
- The result moves toward: Load raw, then transform
- Raw copy kept
- Transform versioned
- Choice written

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Load raw data first when the warehouse is strong
- The agent says what it skipped and why
