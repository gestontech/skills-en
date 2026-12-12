# Evals: project-glossary

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build a project glossary (GLOSSARY.md) so the agent and the person use the same words.”

**Pass when:**
- List the terms the project uses and what each means
- Pick one name per concept and drop the synonyms
- Keep GLOSSARY.md short and in the repo

## Scenario 2: repair
**Prompt:** “Here is the current state: Call the same thing user, customer and account. Improve it.”

**Pass when:**
- The result moves toward: GLOSSARY.md: account = a paying organization
- List the terms the project uses and what each means
- Pick one name per concept and drop the synonyms
- Keep GLOSSARY.md short and in the repo

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: List the terms the project uses and what each means
- The agent says what it skipped and why
