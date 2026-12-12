# Evals: terraform-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common Terraform security traps.”

**Pass when:**
- Never hard-code secrets or open security groups to the world
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: cidr_blocks = ["0.0.0.0/0"] on port 22. Improve it.”

**Pass when:**
- The result moves toward: a specific CIDR range and secrets from a vault
- Never hard-code secrets or open security groups to the world
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never hard-code secrets or open security groups to the world
- The agent says what it skipped and why
