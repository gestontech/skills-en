# Evals: model-selection

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: pick the right model for the job.”

**Pass when:**
- Match model size to task difficulty
- Use a fast model for simple, high-volume work
- Use a strong model for planning and hard reasoning

## Scenario 2: repair
**Prompt:** “Here is the current state: The biggest model for every small task. Improve it.”

**Pass when:**
- The result moves toward: Small model for formatting, strong model for design
- Match model size to task difficulty
- Use a fast model for simple, high-volume work
- Use a strong model for planning and hard reasoning

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Match model size to task difficulty
- The agent says what it skipped and why
