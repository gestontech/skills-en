# Evals: infrastructure-as-code

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: describe infrastructure in files.”

**Pass when:**
- Describe infrastructure in versioned files
- Review changes like code
- Never edit production by hand

## Scenario 2: repair
**Prompt:** “Here is the current state: Click around the console to change servers. Improve it.”

**Pass when:**
- The result moves toward: Terraform plan reviewed in a pull request
- Describe infrastructure in versioned files
- Review changes like code
- Never edit production by hand

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Describe infrastructure in versioned files
- The agent says what it skipped and why
