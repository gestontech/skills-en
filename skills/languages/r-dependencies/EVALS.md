# Evals: r-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage r packages.”

**Pass when:**
- renv lock committed
- R version noted
- Packages maintained

## Scenario 2: repair
**Prompt:** “Here is the current state: Install packages by hand each time. Improve it.”

**Pass when:**
- The result moves toward: renv restore
- renv lock committed
- R version noted
- Packages maintained

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use renv for reproducible libraries
- The agent says what it skipped and why
