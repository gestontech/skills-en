# Evals: github-topics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: be found through topics.”

**Pass when:**
- Add up to 20 relevant topics
- Use terms people search for
- Include the language and use case

## Scenario 2: repair
**Prompt:** “Here is the current state: No topics or fifty unrelated ones. Improve it.”

**Pass when:**
- The result moves toward: python, cli, markdown, productivity
- Add up to 20 relevant topics
- Use terms people search for
- Include the language and use case

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Add up to 20 relevant topics
- The agent says what it skipped and why
