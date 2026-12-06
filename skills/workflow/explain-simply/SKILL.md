---
name: explain-simply
description: Restate what was just said in plain language with the missing context. Run as soon as a message does not land.
disable-model-invocation: true
---

# explain-simply

## Goal
Understand each other without jargon.

## When to use
As soon as an agent reply is unclear or too technical.

## Steps
1. Restate the main idea in two plain sentences.
2. Give an everyday example.
3. Explain remaining technical words one by one in a line.
4. Ask if it is clear, without repeating.

## Rules
- Use the vocabulary of GLOSSARY.md if it exists.
- No new technical term.
- Ten lines maximum.

## Expected output
A short explanation and one example.

## Evals
See [EVALS.md](EVALS.md).
