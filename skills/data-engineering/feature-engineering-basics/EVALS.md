# Evals: feature-engineering-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: prepare inputs for models.”

**Pass when:**
- No leakage
- Same code both places
- Features documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Different formulas in training and production. Improve it.”

**Pass when:**
- The result moves toward: One shared feature code
- No leakage
- Same code both places
- Features documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Compute features the same way in training and serving
- The agent says what it skipped and why
