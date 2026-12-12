# Evals: threat-modeling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: think like an attacker early.”

**Pass when:**
- Draw the system and its trust boundaries
- List what could go wrong at each point
- Rank by impact and likelihood

## Scenario 2: repair
**Prompt:** “Here is the current state: Start building and think about security later. Improve it.”

**Pass when:**
- The result moves toward: A one-page diagram with the top five threats
- Draw the system and its trust boundaries
- List what could go wrong at each point
- Rank by impact and likelihood

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Draw the system and its trust boundaries
- The agent says what it skipped and why
