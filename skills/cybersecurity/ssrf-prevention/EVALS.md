# Evals: ssrf-prevention

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: stop server-side request forgery.”

**Pass when:**
- Private ranges blocked
- Allow-list used
- Redirects controlled

## Scenario 2: repair
**Prompt:** “Here is the current state: Fetch any URL a user gives. Improve it.”

**Pass when:**
- The result moves toward: Fetch only from approved hosts
- Private ranges blocked
- Allow-list used
- Redirects controlled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Allow-list outbound destinations
- The agent says what it skipped and why
