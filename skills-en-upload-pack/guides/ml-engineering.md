# 🧮 Machine learning engineering

*Datasets, evaluation and serving models responsibly*

ML engineering makes models reliable: versioned data, honest evaluation, reproducible pipelines and safe serving.

## Why this matters

Impressive notebooks fail in production without versioning, monitoring and defenses.

## The mental model

- **Version data and models together.**
- **Evaluate on untouched data.**
- **Automate the pipeline.**

## The playbook

1. Record dataset versions and fixed splits with every model.
2. Track experiments: parameters, metrics, artifacts.
3. Hold out a test set; compare against a simple baseline and subgroups.
4. Try prompting and retrieval before fine-tuning language models.
5. Serve models with batching, timeouts and monitored latency.
6. Treat model input as untrusted and limit tool permissions.

## Common mistakes

- Overwriting the training file.
- Reporting training accuracy.
- Tuning on the test set.
- Loading the model on every request.
- Embedding whole documents as one vector.
- Letting a model run any command.

## Worked example

| Concern | Practice |
|---|---|
| Data | Immutable versions with licenses noted |
| Evaluation | Held-out set, baseline, subgroup checks |
| Serving | Keep loaded, set limits, track latency |
| Security | Allow-listed tools, confirm actions |
| Retraining | Pipeline with gates and rollback |

## When to do what

| Situation | Do this |
|---|---|
| Need better answers | Prompting and retrieval first |
| Results unreliable | Check leakage and splits |
| Costs high | Smaller model for easy cases |
| Drift suspected | Monitor inputs and quality |

## Checklist

- [ ] Dataset versions recorded.
- [ ] Test set untouched.
- [ ] Baseline beaten.
- [ ] Pipeline reproducible.
- [ ] Serving limits and monitoring set.
- [ ] Prompt-injection defenses tested.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`dataset-versioning`](../skills/ml-engineering/dataset-versioning/SKILL.md) | Version your data |
| [`embeddings-basics`](../skills/ml-engineering/embeddings-basics/SKILL.md) | Use embeddings well |
| [`experiment-tracking`](../skills/ml-engineering/experiment-tracking/SKILL.md) | Track experiments |
| [`fine-tuning-basics`](../skills/ml-engineering/fine-tuning-basics/SKILL.md) | Fine-tune sensibly |
| [`inference-serving`](../skills/ml-engineering/inference-serving/SKILL.md) | Serve models reliably |
| [`ml-pipelines`](../skills/ml-engineering/ml-pipelines/SKILL.md) | Automate training and deployment |
| [`model-evaluation`](../skills/ml-engineering/model-evaluation/SKILL.md) | Evaluate honestly |
| [`prompt-injection-defense`](../skills/ml-engineering/prompt-injection-defense/SKILL.md) | Defend language model apps |
