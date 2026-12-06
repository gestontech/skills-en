# Evals: anti-slop-ui

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make an interface look professional, not ai-generated.”

**Pass when:**
- Mobile screenshot readable without zooming
- One font and one accent
- No placeholder text

## Scenario 2: repair
**Prompt:** “Here is the current state: Purple gradient on white with six identical cards. Improve it.”

**Pass when:**
- The result moves toward: Neutral background, one blue accent, blocks of different sizes
- Mobile screenshot readable without zooming
- One font and one accent
- No placeholder text

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One typeface with two weights
- The agent says what it skipped and why
