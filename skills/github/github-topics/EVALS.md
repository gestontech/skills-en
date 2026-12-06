# Evals: github-topics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: be found through topics.”

**Pass when:**
- Topics added
- Description filled
- Website linked

## Scenario 2: repair
**Prompt:** “Here is the current state: No topics. Improve it.”

**Pass when:**
- The result moves toward: claude-code, ai-skills, agent-skills
- Topics added
- Description filled
- Website linked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Five to eight topics
- The agent says what it skipped and why
