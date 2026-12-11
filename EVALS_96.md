# Evals: fine-tuning-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: fine-tune sensibly.”

**Pass when:**
- Baseline measured
- Data cleaned
- Eval set separate

## Scenario 2: repair
**Prompt:** “Here is the current state: Fine-tune on 20 messy examples. Improve it.”

**Pass when:**
- The result moves toward: Curated dataset
- Baseline measured
- Data cleaned
- Eval set separate

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Try prompting and retrieval first
- The agent says what it skipped and why
