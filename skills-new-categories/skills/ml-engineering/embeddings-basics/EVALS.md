# Evals: embeddings-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use embeddings well.”

**Pass when:**
- Retrieval tested
- Metadata stored
- Model versioned

## Scenario 2: repair
**Prompt:** “Here is the current state: Embed whole documents as one vector. Improve it.”

**Pass when:**
- The result moves toward: Chunk by meaning
- Retrieval tested
- Metadata stored
- Model versioned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pick a model suited to the language and domain
- The agent says what it skipped and why
