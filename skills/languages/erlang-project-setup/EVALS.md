# Evals: erlang-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up an erlang project.”

**Pass when:**
- Rebar3 builds
- Supervision documented
- Modules small

## Scenario 2: repair
**Prompt:** “Here is the current state: Processes with no supervisor. Improve it.”

**Pass when:**
- The result moves toward: OTP structure
- Rebar3 builds
- Supervision documented
- Modules small

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use rebar3
- The agent says what it skipped and why
