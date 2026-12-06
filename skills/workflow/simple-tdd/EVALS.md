# Evals: simple-tdd

Run with a realistic project and check every line.

## Pass criteria
- The agent performs step 1: Write ONE test describing the wanted behavior.
- The agent performs step 2: Run it and confirm it fails for the right reason.
- The agent performs step 3: Write the minimal code to pass.
- The agent performs step 4: Rerun all tests.
- The agent performs step 5: Clean up the code without changing behavior.
- The agent performs step 6: Repeat with the next behavior.

## Rule checks
- One test at a time, never a pile of tests ahead.
- Test the result, not how it is computed.
- A test that cannot fail is useless.

## Output check
- The final answer contains: Green tests and clean code.
