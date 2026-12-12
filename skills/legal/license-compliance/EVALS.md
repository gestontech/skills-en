# Evals: license-compliance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: respect open-source licenses.”

**Pass when:**
- List your dependencies and their licenses
- Check they fit your use
- Keep notices and attributions

## Scenario 2: repair
**Prompt:** “Here is the current state: Copy GPL code into a closed product. Improve it.”

**Pass when:**
- The result moves toward: An automated license report in CI
- List your dependencies and their licenses
- Check they fit your use
- Keep notices and attributions

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: List your dependencies and their licenses
- The agent says what it skipped and why
