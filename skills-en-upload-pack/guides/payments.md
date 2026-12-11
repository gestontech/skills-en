# 💳 Payments and billing

*Checkout, webhooks and subscriptions that do not lose money or trust*

Payments are where small mistakes cost real money. Treat the provider’s events as the source of truth and make every handler safe to run twice.

## Why this matters

Duplicate charges, missed renewals and silent failures destroy trust quickly.

## The mental model

- **The webhook is truth.** The browser return is a hint.
- **Idempotency everywhere.** Retries happen.
- **Be clear about money.** Show totals early, cancel easily.

## The playbook

1. Use a hosted checkout or the provider’s components; never handle raw card numbers yourself.
2. Verify webhook signatures and store event ids.
3. Mark orders paid only when the webhook confirms.
4. Make handlers idempotent so repeated events do nothing.
5. Show next charge date, send renewal reminders, allow cancel in two taps.
6. Retry failed payments with a clear email sequence.

## Common mistakes

- Marking paid when the user returns to the site.
- Forcing account creation before payment.
- Surprise fees at the last step.
- Hiding the cancel link.
- Storing card details.
- No process for disputes.

## Worked example

| Event | Handling |
|---|---|
| Payment succeeded | Verify signature, record event id, fulfill once |
| Payment failed | Notify the customer; retry per schedule |
| Duplicate event | Ignore because the id was already processed |
| Refund requested | Process, notify, record the reason |
| Dispute opened | Gather evidence within the deadline |

## When to do what

| Situation | Do this |
|---|---|
| Selling once | Simple hosted checkout |
| Recurring revenue | Subscriptions with dunning emails |
| High fraud risk | Use provider risk tools and review flagged orders |
| Many countries | Show local methods and tax-inclusive prices where required |

## Checklist

- [ ] Signatures verified.
- [ ] Handlers are idempotent.
- [ ] Paid state comes from webhooks.
- [ ] Totals and costs are visible early.
- [ ] Cancel path is simple.
- [ ] Refund and dispute process written.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`checkout-flow`](../skills/payments/checkout-flow/SKILL.md) | A checkout that converts |
| [`fraud-basics`](../skills/payments/fraud-basics/SKILL.md) | Reduce payment fraud |
| [`payment-webhooks`](../skills/payments/payment-webhooks/SKILL.md) | Trust payment events safely |
| [`subscription-billing`](../skills/payments/subscription-billing/SKILL.md) | Subscriptions without surprises |
