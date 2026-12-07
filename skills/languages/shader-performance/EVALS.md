# Evals: shader-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make shaders fast.”

**Pass when:**
- GPU profile read
- Fetches minimized
- Branches reduced

## Scenario 2: repair
**Prompt:** “Here is the current state: Heavy math per pixel that could be precomputed. Improve it.”

**Pass when:**
- The result moves toward: Precompute
- GPU profile read
- Fetches minimized
- Branches reduced

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Reduce branching divergence
- The agent says what it skipped and why
