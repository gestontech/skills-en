# Evals: memory-on-mobile

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: stay within memory limits.”

**Pass when:**
- No leaks found
- Images sized
- Memory stable

## Scenario 2: repair
**Prompt:** “Here is the current state: Load full-size photos in lists. Improve it.”

**Pass when:**
- The result moves toward: Decode to display size
- No leaks found
- Images sized
- Memory stable

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Downscale images to display size
- The agent says what it skipped and why
