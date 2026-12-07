# Evals: zig-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid zig memory bugs.”

**Pass when:**
- Safety checks on where it matters
- Slices used
- Parsers fuzzed

## Scenario 2: repair
**Prompt:** “Here is the current state: Raw pointers for convenience. Improve it.”

**Pass when:**
- The result moves toward: Slices
- Safety checks on where it matters
- Slices used
- Parsers fuzzed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Prefer ReleaseSafe for safety checks
- The agent says what it skipped and why
