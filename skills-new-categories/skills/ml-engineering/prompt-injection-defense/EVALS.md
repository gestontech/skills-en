# Evals: prompt-injection-defense

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: defend language model apps.”

**Pass when:**
- Permissions minimal
- Actions confirmed
- Attacks tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Let the model run any command. Improve it.”

**Pass when:**
- The result moves toward: Allow-listed tools
- Permissions minimal
- Actions confirmed
- Attacks tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Treat model input as untrusted
- The agent says what it skipped and why
