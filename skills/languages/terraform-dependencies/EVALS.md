# Evals: terraform-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage Terraform dependencies.”

**Pass when:**
- Manage dependencies with required_providers with version constraints and .terraform.lock.hcl
- Commit the lock file or pinned versions
- Audit with tfsec or trivy config in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: Install whatever version is latest on the day. Improve it.”

**Pass when:**
- The result moves toward: Required_providers with version constraints and .terraform.lock.hcl, checked by tfsec or trivy config
- Manage dependencies with required_providers with version constraints and .terraform.lock.hcl
- Commit the lock file or pinned versions
- Audit with tfsec or trivy config in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Manage dependencies with required_providers with version constraints and .terraform.lock.hcl
- The agent says what it skipped and why
