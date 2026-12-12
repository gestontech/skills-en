# Evals: color-scales

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build usable color scales.”

**Pass when:**
- Generate scales from a base color
- Keep steps perceptually even
- Check contrast for each pairing

## Scenario 2: repair
**Prompt:** “Here is the current state: A handpicked color for every use. Improve it.”

**Pass when:**
- The result moves toward: Blue 100 to 900 with contrast notes
- Generate scales from a base color
- Keep steps perceptually even
- Check contrast for each pairing

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Generate scales from a base color
- The agent says what it skipped and why
