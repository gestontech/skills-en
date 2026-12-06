# Evals: storytelling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: tell a story.”

**Pass when:**
- True story
- Precise details
- Closing message

## Scenario 2: repair
**Prompt:** “Here is the current state: “Our company is a leader”. Improve it.”

**Pass when:**
- The result moves toward: “In March my first client waited 3 days”
- True story
- Precise details
- Closing message

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One character, one problem, one solution
- The agent says what it skipped and why
