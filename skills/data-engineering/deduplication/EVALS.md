# Evals: deduplication

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: remove duplicates safely.”

**Pass when:**
- Key defined
- Removals logged
- Counts reconciled

## Scenario 2: repair
**Prompt:** “Here is the current state: Delete rows that look similar. Improve it.”

**Pass when:**
- The result moves toward: Keep the newest per key
- Key defined
- Removals logged
- Counts reconciled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define a unique key
- The agent says what it skipped and why
