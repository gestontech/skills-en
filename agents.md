# 🧭 Working with AI coding agents

*Give a fast colleague a clear goal and a way to prove it*

Coding agents are fast, tireless and forgetful. Treat one like a very quick junior colleague who has read a lot, remembers nothing between sessions, and will happily build the wrong thing with total confidence. Your job is to give it a clear goal, the right context, and a way to prove it is right.

## Why this matters

Most bad results come from the request, not the model. A vague goal produces a plausible answer to a different question. A giant task produces a giant diff nobody can review. No verification produces code that looks right and is not.

## The mental model

| The agent is good at | The agent is weak at |
|---|---|
| Typing code quickly | Knowing what you actually want |
| Applying well-known patterns | Remembering earlier sessions |
| Reading many files fast | Judging trade-offs in your business |
| Repeating a change across files | Noticing what it did not test |

## The playbook

1. **Define done.** Write one sentence that a stranger could check: “A user can reset their password by email and the old link stops working after use.”
2. **Give context.** Point to the files that matter, the commands to run and test, and the conventions to follow. Paste the full error message, not a summary.
3. **Plan before code.** Ask for a plan of five lines or fewer. Fix the plan, not the code.
4. **Work in small verified steps.** One step, one check, one commit. Never accept two steps at once.
5. **Review the diff like a pull request.** Read every changed file. Look for added dependencies, hard-coded secrets, deleted tests and unrelated edits.
6. **Capture what you learned.** Add a line to the project instructions file or write a short handoff so the next session starts informed.

## Anatomy of a good request

| Part | Example |
|---|---|
| Goal | Add password reset by email |
| Context | Auth code lives in `src/auth/`; run tests with `npm test` |
| Constraints | No new dependencies; reuse the existing mailer |
| Output | A small diff plus the commands you ran |
| Verification | A test that fails before the change and passes after |

## Common mistakes

- Asking for “a whole app” in one message.
- Letting the agent choose and install dependencies silently.
- Pasting secrets or production data into a conversation.
- Trusting generated tests that assert nothing meaningful.
- Not committing between steps, so nothing can be undone.
- Mixing unrelated tasks in one long session until the context is polluted.
- Skipping the plan because “it is a small change”.
- Accepting a fix that silences an error instead of removing its cause.
- Never starting a fresh session, even when answers get worse.
- Giving the agent more permissions than the task needs.

## Worked example: password reset

1. **Goal:** reset by email; link works once; expires in 30 minutes.
2. **Plan (agent proposes, you edit):** add a token table; add a request endpoint; add a confirm endpoint; send the email; add tests.
3. **Step 1:** write a failing test for token expiry. Run it. Watch it fail for the right reason.
4. **Step 2:** implement just enough to pass. Run all tests. Commit.
5. **Step 3 and on:** repeat for single use, then the email, then the user interface.
6. **Review:** check that tokens are random and stored hashed, that the response does not reveal whether an account exists, and that sessions are invalidated after a reset.

## When to do what

| Situation | Do this |
|---|---|
| Answers are drifting or contradictory | Start a fresh session with a handoff |
| Two independent tasks | Use separate sessions or subagents, never the same files |
| A bug resists two attempts | Stop, reproduce it with a failing test, then ask again |
| You do not understand a change | Ask for a plain-language explanation before accepting |

## Checklist

- [ ] Done is defined in one checkable sentence.
- [ ] The agent has the files, commands and conventions it needs.
- [ ] A short plan was approved before any code.
- [ ] Each step was verified and committed.
- [ ] The full diff was reviewed, including dependencies.
- [ ] No secrets or personal data were shared.
- [ ] A note was left for the next session.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`agent-context`](../skills/agents/agent-context/SKILL.md) | Give the right context |
| [`agent-debugging`](../skills/agents/agent-debugging/SKILL.md) | Debug with method |
| [`agent-documentation`](../skills/agents/agent-documentation/SKILL.md) | Document for the next agent |
| [`agent-guardrails`](../skills/agents/agent-guardrails/SKILL.md) | Limit the risks |
| [`agent-tools`](../skills/agents/agent-tools/SKILL.md) | Choose tools carefully |
| [`agent-written-tests`](../skills/agents/agent-written-tests/SKILL.md) | Have agents write useful tests |
| [`ai-code-review`](../skills/agents/ai-code-review/SKILL.md) | Review generated code |
| [`clear-prompts`](../skills/agents/clear-prompts/SKILL.md) | Write good requests |
| [`context-budget`](../skills/agents/context-budget/SKILL.md) | Spend context wisely |
| [`mcp-server-basics`](../skills/agents/mcp-server-basics/SKILL.md) | Build a small MCP server |
| [`model-selection`](../skills/agents/model-selection/SKILL.md) | Pick the right model for the job |
| [`plan-before-code`](../skills/agents/plan-before-code/SKILL.md) | Plan before writing |
| [`prompt-evals`](../skills/agents/prompt-evals/SKILL.md) | Test your prompts and skills |
| [`small-commits`](../skills/agents/small-commits/SKILL.md) | A clean history |
| [`subagent-delegation`](../skills/agents/subagent-delegation/SKILL.md) | Delegate to subagents well |
| [`build-in-slices`](../skills/workflow/build-in-slices/SKILL.md) | Build the project one step at a time with verification at each step. Use with STEPS.md. |
| [`diagnose-a-bug`](../skills/workflow/diagnose-a-bug/SKILL.md) | Looping method for hard bugs: reproduce, minimize, hypothesize, measure, fix, protect with a test. |
| [`explain-simply`](../skills/workflow/explain-simply/SKILL.md) | Restate what was just said in plain language with the missing context. Run as soon as a message does not land. |
| [`handoff`](../skills/workflow/handoff/SKILL.md) | Summarize the conversation into a handoff document so another agent, or you tomorrow, can continue without loss. |
| [`interview-me`](../skills/workflow/interview-me/SKILL.md) | Methodical interview about a project or idea, one question at a time, until everything is clear. Run before writing code. |
| [`launch-on-github`](../skills/workflow/launch-on-github/SKILL.md) | Prepare and launch a GitHub repository: README, topics, demo, release, launch messages. No bought stars. |
| [`project-glossary`](../skills/workflow/project-glossary/SKILL.md) | Build a project glossary (GLOSSARY.md) so the agent and the person use the same words. |
| [`session-retro`](../skills/workflow/session-retro/SKILL.md) | End-of-session review: what wasted time and how to prevent it (instructions, tests, tooling). |
| [`simple-tdd`](../skills/workflow/simple-tdd/SKILL.md) | Test-driven development: write a failing test, make it pass, clean up. Use for any function with a clear rule. |
| [`split-into-steps`](../skills/workflow/split-into-steps/SKILL.md) | Split a spec into small testable steps in the right order. Use before coding. |
| [`throwaway-prototype`](../skills/workflow/throwaway-prototype/SKILL.md) | Build a throwaway prototype to answer a design question (screen or logic) before building for real. |
| [`two-axis-review`](../skills/workflow/two-axis-review/SKILL.md) | Review on two axes: project standards and the original request. Use before approving a change. |
| [`which-skill`](../skills/workflow/which-skill/SKILL.md) | Router: describe your situation and get the right skill to run. Use when you do not know where to start. |
| [`write-for-agents`](../skills/workflow/write-for-agents/SKILL.md) | Write instructions an agent actually follows (AGENTS.md, skills): short, precise, verifiable. |
| [`write-the-spec`](../skills/workflow/write-the-spec/SKILL.md) | Turn a conversation into a one-page project spec (SPEC.md). Use after interview-me. |
