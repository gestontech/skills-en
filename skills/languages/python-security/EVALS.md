# Evals: python-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common Python security traps.”

**Pass when:**
- Never unpickle untrusted data or call eval on input
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: pickle.loads(request.body). Improve it.”

**Pass when:**
- The result moves toward: json.loads(request.body) then validate
- Never unpickle untrusted data or call eval on input
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never unpickle untrusted data or call eval on input
- The agent says what it skipped and why
