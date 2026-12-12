# Evals: agent-context

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: give the right context.”

**Pass when:**
- Give the goal, the constraints and the files that matter
- Point to existing examples to imitate
- Keep the context short and relevant

## Scenario 2: repair
**Prompt:** “Here is the current state: Paste the whole repository into the prompt. Improve it.”

**Pass when:**
- The result moves toward: Goal, three relevant files and one example to follow
- Give the goal, the constraints and the files that matter
- Point to existing examples to imitate
- Keep the context short and relevant

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Give the goal, the constraints and the files that matter
- The agent says what it skipped and why
