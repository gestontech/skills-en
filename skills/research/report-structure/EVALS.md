# Evals: report-structure

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: structure a report.”

**Pass when:**
- Start with the conclusion and recommendation
- Follow with evidence in order of importance
- Keep sections short

## Scenario 2: repair
**Prompt:** “Here is the current state: A chronological story of everything you did. Improve it.”

**Pass when:**
- The result moves toward: One-page summary, findings, appendix
- Start with the conclusion and recommendation
- Follow with evidence in order of importance
- Keep sections short

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Start with the conclusion and recommendation
- The agent says what it skipped and why
