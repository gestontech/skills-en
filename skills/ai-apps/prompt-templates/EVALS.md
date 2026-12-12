# Evals: prompt-templates

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage prompts like code.”

**Pass when:**
- Keep prompts in versioned files
- Use placeholders for variables
- Test every change

## Scenario 2: repair
**Prompt:** “Here is the current state: A prompt built from string pieces across the code. Improve it.”

**Pass when:**
- The result moves toward: prompts/summary.v3 with named variables
- Keep prompts in versioned files
- Use placeholders for variables
- Test every change

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep prompts in versioned files
- The agent says what it skipped and why
