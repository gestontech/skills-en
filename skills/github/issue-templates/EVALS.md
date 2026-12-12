# Evals: issue-templates

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: issue templates.”

**Pass when:**
- Provide a template for bugs and for ideas
- Ask for steps, expected and actual result
- Ask for versions

## Scenario 2: repair
**Prompt:** “Here is the current state: Issues titled it does not work. Improve it.”

**Pass when:**
- The result moves toward: Bug template with steps, versions and logs
- Provide a template for bugs and for ideas
- Ask for steps, expected and actual result
- Ask for versions

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Provide a template for bugs and for ideas
- The agent says what it skipped and why
