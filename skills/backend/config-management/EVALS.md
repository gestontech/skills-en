# Evals: config-management

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage configuration.”

**Pass when:**
- Keep configuration outside the code
- Validate it at startup
- Use one source per environment

## Scenario 2: repair
**Prompt:** “Here is the current state: Production URLs hard-coded in the source. Improve it.”

**Pass when:**
- The result moves toward: Config loaded and validated at startup
- Keep configuration outside the code
- Validate it at startup
- Use one source per environment

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep configuration outside the code
- The agent says what it skipped and why
