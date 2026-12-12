# Evals: app-review-guidelines

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: pass store review.”

**Pass when:**
- Read the current store guidelines before you build
- Explain permissions and data use honestly
- Provide demo access for reviewers

## Scenario 2: repair
**Prompt:** “Here is the current state: Submit with placeholder content and a broken login. Improve it.”

**Pass when:**
- The result moves toward: Demo account, privacy details and a tested build
- Read the current store guidelines before you build
- Explain permissions and data use honestly
- Provide demo access for reviewers

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Read the current store guidelines before you build
- The agent says what it skipped and why
