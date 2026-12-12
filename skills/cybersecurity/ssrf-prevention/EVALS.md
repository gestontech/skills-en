# Evals: ssrf-prevention

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: stop server-side request forgery.”

**Pass when:**
- Allow only known hosts when fetching URLs
- Block internal and metadata addresses
- Resolve DNS and check the final IP

## Scenario 2: repair
**Prompt:** “Here is the current state: Fetch any URL a user supplies. Improve it.”

**Pass when:**
- The result moves toward: An allowlist of hosts and blocked private ranges
- Allow only known hosts when fetching URLs
- Block internal and metadata addresses
- Resolve DNS and check the final IP

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Allow only known hosts when fetching URLs
- The agent says what it skipped and why
