# Evals: mcp-server-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build a small MCP server.”

**Pass when:**
- Expose a few focused tools
- Validate every input
- Return clear errors

## Scenario 2: repair
**Prompt:** “Here is the current state: A server that runs arbitrary shell commands. Improve it.”

**Pass when:**
- The result moves toward: Two typed tools with validated arguments
- Expose a few focused tools
- Validate every input
- Return clear errors

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Expose a few focused tools
- The agent says what it skipped and why
