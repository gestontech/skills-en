# Evals: mcp-server-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build a small mcp server.”

**Pass when:**
- Tool names clear
- Inputs validated
- Errors are readable

## Scenario 2: repair
**Prompt:** “Here is the current state: One tool that does everything. Improve it.”

**Pass when:**
- The result moves toward: Five focused tools
- Tool names clear
- Inputs validated
- Errors are readable

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Expose few, well-named tools
- The agent says what it skipped and why
