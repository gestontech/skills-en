# Evals: partitioning-tables

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: split large tables.”

**Pass when:**
- Queries prune partitions
- Retention automated
- Maintenance tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Delete millions of rows nightly. Improve it.”

**Pass when:**
- The result moves toward: Drop a partition
- Queries prune partitions
- Retention automated
- Maintenance tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Partition by time or key
- The agent says what it skipped and why
