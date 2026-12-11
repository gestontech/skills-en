# 🏗️ Software architecture

*Structure that supports change instead of resisting it*

Architecture is the set of decisions that are expensive to change. Good architecture keeps options open, makes the common change cheap and the dangerous change hard. It is mostly about boundaries.

## Why this matters

Teams slow down not because code is hard to write but because it is hard to change safely. Clear boundaries, recorded decisions and honest trade-offs keep speed high as the system grows.

## The mental model

- **Boundaries beat technology.** Where you draw lines matters more than which tool you pick.
- **Defer expensive decisions** until you have evidence.
- **Optimize for change**, not for an imagined future scale.

## The usual path

| Stage | Good default |
|---|---|
| Idea to first users | One deployable application, one database |
| Growing team | Modular monolith: modules by domain with enforced boundaries |
| Hot spot or separate team | Extract one service for a clear reason |
| Large scale | Events, queues, caches and replicas where measured |

Splitting into many services early mostly adds network failures, deployment complexity and debugging pain.

## The playbook

1. **Write down the goals and constraints:** users, load, team size, budget, compliance.
2. **Model the domain:** use the business’s words; find the parts that change together.
3. **Draw boundaries:** modules with clear public interfaces; no reaching into another module’s data.
4. **Keep the core independent:** business rules should not import frameworks or databases directly.
5. **Record decisions:** one short page each, with context, options, choice and consequences.
6. **Plan for failure:** timeouts, retries with backoff, idempotency, graceful degradation.
7. **Measure, then scale the bottleneck:** do not scale everything.
8. **Pay down debt steadily:** keep a visible list and reserve capacity each cycle.

## Questions that expose weak designs

- What happens when this dependency is down for ten minutes?
- Who owns this data, and who may change it?
- How would we roll this back at 3 in the morning?
- What is the first thing that breaks at ten times the load?
- Can a new teammate change this module without reading the others?

## Common mistakes

- Microservices before there is a reason.
- Shared database tables used by many services.
- Frameworks imported into the business rules.
- Caches without invalidation plans.
- Designing for a million users with a hundred.
- Decisions made in chat and forgotten.
- A big rewrite promised “when we have time”.

## Worked example: a small subscription product

| Question | Decision | Why |
|---|---|---|
| Shape | Modular monolith | Small team; one deployment |
| Modules | Accounts, Billing, Content, Notifications | Change for different reasons |
| Data | One relational database; each module owns its tables | Simple transactions; clear ownership |
| Payments | Provider webhooks with signature checks, idempotent handlers | Money events must not be processed twice |
| Slow work | A job queue for emails and exports | Keep requests fast |
| Scaling later | Read replica and cache when measured | Avoid premature complexity |

Each row becomes a short decision record in the repository.

## A decision record template

```markdown
# ADR-007: Use a job queue for emails
Status: Accepted
Context: Sending email inside requests adds seconds and fails unpredictably.
Decision: Queue email jobs; retry with backoff; alert on dead letters.
Consequences: Faster requests; need monitoring for the queue.
```

## Checklist

- [ ] Goals, constraints and team size are written down.
- [ ] Modules have clear boundaries and owners.
- [ ] Business rules are free of framework imports.
- [ ] Failure modes and rollbacks are planned.
- [ ] Decisions are recorded in the repository.
- [ ] A technical-debt list exists and is reviewed.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`architecture-decision-records`](../skills/architecture/architecture-decision-records/SKILL.md) | Record decisions |
| [`caching-layers`](../skills/architecture/caching-layers/SKILL.md) | Layer caches deliberately |
| [`capacity-planning`](../skills/architecture/capacity-planning/SKILL.md) | Plan resources ahead |
| [`domain-modeling`](../skills/architecture/domain-modeling/SKILL.md) | Model the business, not the tables |
| [`event-driven-basics`](../skills/architecture/event-driven-basics/SKILL.md) | Use events deliberately |
| [`hexagonal-architecture`](../skills/architecture/hexagonal-architecture/SKILL.md) | Isolate core logic |
| [`microservices-tradeoffs`](../skills/architecture/microservices-tradeoffs/SKILL.md) | Weigh service splits honestly |
| [`modular-monolith`](../skills/architecture/modular-monolith/SKILL.md) | Start with one well-structured app |
| [`scalability-planning`](../skills/architecture/scalability-planning/SKILL.md) | Plan capacity with numbers |
| [`tech-debt-management`](../skills/architecture/tech-debt-management/SKILL.md) | Manage technical debt |
