# Evals: incremental-loads

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: load only what changed.”

**Pass when:**
- Track a watermark such as updated_at
- Load only new and changed rows
- Handle deletes deliberately

## Scenario 2: repair
**Prompt:** “Here is the current state: Reload the full table every night. Improve it.”

**Pass when:**
- The result moves toward: Load rows changed since the last watermark
- Track a watermark such as updated_at
- Load only new and changed rows
- Handle deletes deliberately

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Track a watermark such as updated_at
- The agent says what it skipped and why
