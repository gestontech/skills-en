# Evals: asset-pipeline

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep assets organized.”

**Pass when:**
- Naming consistent
- Build size tracked
- Import scripted

## Scenario 2: repair
**Prompt:** “Here is the current state: Raw uncompressed assets in the build. Improve it.”

**Pass when:**
- The result moves toward: Compressed, automated pipeline
- Naming consistent
- Build size tracked
- Import scripted

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Name files consistently
- The agent says what it skipped and why
