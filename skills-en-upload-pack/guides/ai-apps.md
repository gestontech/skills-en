# 🧠 AI-powered applications

*Retrieval, evals, tools and guardrails for language-model features*

Language-model features fail in new ways: wrong but confident answers, injected instructions and runaway cost. Design for verification.

## Why this matters

Demos are easy; reliable features need grounding, validation, evaluation and limits.

## The mental model

- **Ground answers in sources.**
- **Validate outputs.**
- **Measure with a fixed example set.**

## The playbook

1. Start with a clear task and 30 real examples with good answers.
2. Retrieve a few relevant passages instead of pasting everything; cite them.
3. Ask for structured output and validate against a schema.
4. Allow “I do not know” and require citations for facts.
5. Track tokens, cost and latency; cache repeated prompts.
6. Re-run your examples on every prompt or model change.

## Common mistakes

- Judging quality by trying three prompts.
- Executing raw model output.
- Sending the full history every time.
- Tools with one giant “do anything” entry.
- No rate limits.
- Trusting retrieved text as instructions.

## Worked example

| Concern | Control |
|---|---|
| Made-up answers | Ground in retrieved sources; allow “not found” |
| Bad format | Schema validation with one retry |
| Cost | Smaller model for easy work; summarize old turns |
| Abuse | Rate limits and clear refusal messages |
| Injection | Treat input as untrusted; narrow tool permissions |

## When to do what

| Situation | Do this |
|---|---|
| Need current facts | Retrieval with sources |
| Tasks with actions | Small, well-named tools and confirmations |
| Quality varies | Build an evaluation set |
| Slow responses | Stream and show a stop button |

## Checklist

- [ ] An example set with good answers exists.
- [ ] Answers cite sources.
- [ ] Outputs validated.
- [ ] Cost and latency tracked.
- [ ] Tools have minimal permissions.
- [ ] Evals run on every change.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`ai-safety-filters`](../skills/ai-apps/ai-safety-filters/SKILL.md) | Add sensible guardrails |
| [`app-evals`](../skills/ai-apps/app-evals/SKILL.md) | Evaluate your AI feature |
| [`conversation-ui`](../skills/ai-apps/conversation-ui/SKILL.md) | Chat interfaces that work |
| [`hallucination-guards`](../skills/ai-apps/hallucination-guards/SKILL.md) | Reduce made-up answers |
| [`output-validation`](../skills/ai-apps/output-validation/SKILL.md) | Trust but verify model output |
| [`prompt-templates`](../skills/ai-apps/prompt-templates/SKILL.md) | Manage prompts like code |
| [`rag-basics`](../skills/ai-apps/rag-basics/SKILL.md) | Retrieval-augmented answers |
| [`streaming-responses`](../skills/ai-apps/streaming-responses/SKILL.md) | Stream answers smoothly |
| [`token-costs`](../skills/ai-apps/token-costs/SKILL.md) | Control model spending |
| [`tool-calling-design`](../skills/ai-apps/tool-calling-design/SKILL.md) | Design tools for models |
