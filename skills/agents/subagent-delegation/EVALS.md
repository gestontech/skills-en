# Evals: subagent-delegation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: delegate to subagents well.”

**Pass when:**
- Give each subagent one bounded task
- Pass the context it needs, nothing more
- Ask for a short, structured result

## Scenario 2: repair
**Prompt:** “Here is the current state: Delegate the entire project in one message. Improve it.”

**Pass when:**
- The result moves toward: Research this library and return three options in a table
- Give each subagent one bounded task
- Pass the context it needs, nothing more
- Ask for a short, structured result

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Give each subagent one bounded task
- The agent says what it skipped and why
