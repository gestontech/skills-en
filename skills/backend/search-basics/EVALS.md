# Evals: search-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: add useful search.”

**Pass when:**
- Start with the database search you have
- Index the fields people search
- Handle typos and ranking only when needed

## Scenario 2: repair
**Prompt:** “Here is the current state: Run a search cluster for 500 records. Improve it.”

**Pass when:**
- The result moves toward: A full-text index on name and description
- Start with the database search you have
- Index the fields people search
- Handle typos and ranking only when needed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Start with the database search you have
- The agent says what it skipped and why
