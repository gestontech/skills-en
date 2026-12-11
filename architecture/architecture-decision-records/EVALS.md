# Evals: architecture-decision-records

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: record decisions.”

**Pass when:**
- Records dated
- Status clear
- Findable

## Scenario 2: repair
**Prompt:** “Here is the current state: Decisions live in chat history. Improve it.”

**Pass when:**
- The result moves toward: Short records in the repo
- Records dated
- Status clear
- Findable

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One short record per decision
- The agent says what it skipped and why
