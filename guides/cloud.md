# ☁️ Cloud and infrastructure

*Resilient, affordable and recoverable systems*

Cloud success is least privilege, managed services, automation and rehearsed recovery. Complexity is the main enemy.

## Why this matters

Outages, surprise bills and leaked credentials come from manual changes, broad permissions and untested recovery.

## The mental model

- **Managed beats self-run** until proven otherwise.
- **Least privilege everywhere.**
- **Rehearse recovery.**

## The playbook

1. Start with managed services and separate environments.
2. Give each service its own narrow role; avoid long-lived keys.
3. Keep databases in private networks; expose only the load balancer.
4. Describe infrastructure in code and review changes.
5. Set budgets, alerts and mandatory tags.
6. Define recovery goals, back up off-site and run restore drills.

## Common mistakes

- One admin key for everything.
- Public buckets with private files.
- Clicking changes in a console with no record.
- Backups nobody has restored.
- Scaling on CPU alone.
- No incident process.

## Worked example

| Area | Practice |
|---|---|
| Access | Role per service with narrow rights |
| Network | Public edge, private core |
| Deploys | Canary or blue-green with rollback |
| Costs | Budget alert plus owner tags |
| Incidents | One lead, one channel, regular updates |

## When to do what

| Situation | Do this |
|---|---|
| Traffic grows | Autoscale on a real signal like latency |
| Need resilience | Plan failover and rehearse it |
| Spending grows | Review tagged costs monthly |
| Outage | Mitigate first, find the cause later |

## Checklist

- [ ] Environments are separated.
- [ ] Roles are narrow.
- [ ] Infrastructure is in code.
- [ ] Budgets and alerts exist.
- [ ] Restores tested recently.
- [ ] Incident roles defined.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`alerting-rules`](../skills/cloud/alerting-rules/SKILL.md) | Alerts people respond to |
| [`autoscaling`](../skills/cloud/autoscaling/SKILL.md) | Scale with demand |
| [`blue-green-deploys`](../skills/cloud/blue-green-deploys/SKILL.md) | Switch versions without downtime |
| [`canary-releases`](../skills/cloud/canary-releases/SKILL.md) | Release to a few users first |
| [`cloud-architecture-basics`](../skills/cloud/cloud-architecture-basics/SKILL.md) | Design simple cloud systems |
| [`cloud-cost-tagging`](../skills/cloud/cloud-cost-tagging/SKILL.md) | Know who spends what |
| [`container-orchestration`](../skills/cloud/container-orchestration/SKILL.md) | Run containers reliably |
| [`disaster-recovery`](../skills/cloud/disaster-recovery/SKILL.md) | Recover from the worst day |
| [`iam-least-privilege`](../skills/cloud/iam-least-privilege/SKILL.md) | Grant only needed access |
| [`incident-response`](../skills/cloud/incident-response/SKILL.md) | Handle incidents calmly |
| [`load-balancing`](../skills/cloud/load-balancing/SKILL.md) | Spread traffic safely |
| [`log-aggregation`](../skills/cloud/log-aggregation/SKILL.md) | Collect logs in one place |
| [`managed-databases`](../skills/cloud/managed-databases/SKILL.md) | Run databases without pain |
| [`multi-region-basics`](../skills/cloud/multi-region-basics/SKILL.md) | Plan beyond one region |
| [`network-segmentation`](../skills/cloud/network-segmentation/SKILL.md) | Separate network zones |
| [`object-storage-policies`](../skills/cloud/object-storage-policies/SKILL.md) | Lock down storage buckets |
| [`post-incident-review`](../skills/cloud/post-incident-review/SKILL.md) | Learn from failures |
| [`secrets-manager`](../skills/cloud/secrets-manager/SKILL.md) | Store secrets centrally |
| [`serverless-functions`](../skills/cloud/serverless-functions/SKILL.md) | Use functions well |
| [`service-discovery`](../skills/cloud/service-discovery/SKILL.md) | Let services find each other |
