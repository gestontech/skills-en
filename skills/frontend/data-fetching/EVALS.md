# Evals: data-fetching

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: fetch data without chaos.”

**Pass when:**
- Handle loading, error and empty states
- Cancel stale requests
- Cache and deduplicate calls

## Scenario 2: repair
**Prompt:** “Here is the current state: Fetch inside every component on every render. Improve it.”

**Pass when:**
- The result moves toward: One data hook with caching and states
- Handle loading, error and empty states
- Cancel stale requests
- Cache and deduplicate calls

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Handle loading, error and empty states
- The agent says what it skipped and why
