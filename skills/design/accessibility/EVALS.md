# Evals: accessibility

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make the interface usable by everyone.”

**Pass when:**
- Keep text contrast at least 4.5 to 1
- Make every control reachable by keyboard
- Never rely on color alone

## Scenario 2: repair
**Prompt:** “Here is the current state: Gray text on a light gray background. Improve it.”

**Pass when:**
- The result moves toward: Dark text on white with a visible focus ring
- Keep text contrast at least 4.5 to 1
- Make every control reachable by keyboard
- Never rely on color alone

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep text contrast at least 4.5 to 1
- The agent says what it skipped and why
