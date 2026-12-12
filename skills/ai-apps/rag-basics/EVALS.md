# Evals: rag-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: retrieval-augmented answers.”

**Pass when:**
- Split documents into meaningful chunks
- Retrieve a few relevant chunks
- Put them in the prompt with sources

## Scenario 2: repair
**Prompt:** “Here is the current state: Stuff the whole library into the prompt. Improve it.”

**Pass when:**
- The result moves toward: Retrieve the top five chunks and cite them
- Split documents into meaningful chunks
- Retrieve a few relevant chunks
- Put them in the prompt with sources

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Split documents into meaningful chunks
- The agent says what it skipped and why
