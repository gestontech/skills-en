# Evals: prompt-templates

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage prompts like code.”

**Pass when:**
- Prompts under version control
- Variables documented
- Examples pass

## Scenario 2: repair
**Prompt:** “Here is the current state: Prompt strings scattered in code. Improve it.”

**Pass when:**
- The result moves toward: One prompts folder with tests
- Prompts under version control
- Variables documented
- Examples pass

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Store prompts in files
- The agent says what it skipped and why
