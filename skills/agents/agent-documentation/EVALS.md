# Evals: agent-documentation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: document for the next agent.”

**Pass when:**
- Instructions up to date
- Commands tested
- Decisions noted

## Scenario 2: repair
**Prompt:** “Here is the current state: No documentation. Improve it.”

**Pass when:**
- The result moves toward: A 30-line AGENTS.md
- Instructions up to date
- Commands tested
- Decisions noted

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Instructions file at the root
- The agent says what it skipped and why
