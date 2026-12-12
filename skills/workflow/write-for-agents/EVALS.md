# Evals: write-for-agents

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write instructions an agent actually follows (AGENTS.md, skills): short, precise, verifiable.”

**Pass when:**
- Put the most important rule first
- Use short, checkable sentences
- Say what to do, not only what to avoid

## Scenario 2: repair
**Prompt:** “Here is the current state: Write a long essay of vague advice. Improve it.”

**Pass when:**
- The result moves toward: Ten lines: commands to run, rules to follow, how to verify
- Put the most important rule first
- Use short, checkable sentences
- Say what to do, not only what to avoid

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Put the most important rule first
- The agent says what it skipped and why
