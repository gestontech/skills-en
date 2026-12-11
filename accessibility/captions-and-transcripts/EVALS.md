# Evals: captions-and-transcripts

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make media accessible.”

**Pass when:**
- Captions accurate
- Transcript linked
- Controls accessible

## Scenario 2: repair
**Prompt:** “Here is the current state: Autoplay video with no captions. Improve it.”

**Pass when:**
- The result moves toward: Captioned and controllable
- Captions accurate
- Transcript linked
- Controls accessible

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Caption all speech
- The agent says what it skipped and why
