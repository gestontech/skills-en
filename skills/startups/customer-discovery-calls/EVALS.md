# Evals: customer-discovery-calls

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: learn before you build.”

**Pass when:**
- Open questions only
- Notes shared
- Patterns listed

## Scenario 2: repair
**Prompt:** “Here is the current state: Pitch for 30 minutes. Improve it.”

**Pass when:**
- The result moves toward: Listen for 30 minutes
- Open questions only
- Notes shared
- Patterns listed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask about their current process
- The agent says what it skipped and why
