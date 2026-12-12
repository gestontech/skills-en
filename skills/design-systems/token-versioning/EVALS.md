# Evals: token-versioning

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: version design tokens.”

**Pass when:**
- Publish tokens as a versioned package
- Follow semantic versioning
- Describe changes in release notes

## Scenario 2: repair
**Prompt:** “Here is the current state: Silently change the primary color. Improve it.”

**Pass when:**
- The result moves toward: Tokens v2.1.0 with a changelog entry
- Publish tokens as a versioned package
- Follow semantic versioning
- Describe changes in release notes

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Publish tokens as a versioned package
- The agent says what it skipped and why
