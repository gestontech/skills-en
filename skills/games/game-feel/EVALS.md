# Evals: game-feel

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make actions feel good.”

**Pass when:**
- Feedback on every action
- Latency low
- Effects not overbearing

## Scenario 2: repair
**Prompt:** “Here is the current state: Silent, instant, flat actions. Improve it.”

**Pass when:**
- The result moves toward: Short sound and a small screen shake
- Feedback on every action
- Latency low
- Effects not overbearing

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Respond within 100 ms
- The agent says what it skipped and why
