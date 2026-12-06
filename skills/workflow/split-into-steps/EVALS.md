# Evals: split-into-steps

Run with a realistic project and check every line.

## Pass criteria
- The agent performs step 1: Read SPEC.md.
- The agent performs step 2: Find the smallest version that crosses the whole journey (screen, logic, data).
- The agent performs step 3: Write one step per line: visible result and how to verify it.
- The agent performs step 4: Mark which step blocks another.
- The agent performs step 5: Order them: biggest risk first.

## Rule checks
- One step is under one hour.
- Every step can be demonstrated, not just “code written”.
- No “prepare the architecture” step without a visible result.

## Output check
- The final answer contains: A STEPS.md file with checkboxes.
