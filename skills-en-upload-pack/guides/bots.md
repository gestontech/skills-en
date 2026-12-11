# 🤖 Chat bots and messaging

*Bots that behave, stay within the rules and keep users happy*

A bot is a product with a very small interface: text. Short answers, clear commands and graceful failure matter more than clever language.

## Why this matters

Messaging platforms enforce rules and punish spam. Users abandon bots that ramble, forget context or go silent.

## The mental model

- **Answer in three sentences or fewer.** Screens are small.
- **Always offer a way out:** help, menu, stop.
- **Fail politely and visibly.** Silence feels broken.

## The playbook

1. Define the five things the bot does and a help command that lists them.
2. Write short, consistent replies in one tone.
3. Add rate limits per person and ignore repeated messages.
4. Keep only the last ten exchanges for context; clear after a day.
5. Log request types, not private message contents.
6. Test ten scenarios including typos, empty messages and very long text.

## Common mistakes

- Long paragraphs in a chat window.
- Replying to every message with no limit.
- Unsolicited bulk messages, which can get the number blocked.
- Storing sensitive details in logs.
- No stop or opt-out command.
- Shipping without an outage plan.

## Worked example

| Moment | Bot behavior |
|---|---|
| First message | Two-line welcome and five numbered options |
| Unknown input | “I did not understand. Type help.” |
| Spam burst | Slow down and tell the user to try again in a minute |
| Outage | Short apology; retry once; alert the owner |
| User types stop | Confirm and stop messaging |

## When to do what

| Situation | Do this |
|---|---|
| Platform rules unclear | Read the current terms before building |
| Need memory | Short window, explicit clear command |
| Abuse appears | Block list and owner alerts |
| Scaling up | Queue messages and monitor depth |

## Checklist

- [ ] Help and stop commands work.
- [ ] Replies are short and consistent.
- [ ] Rate limits tested.
- [ ] No sensitive data in logs.
- [ ] Outage behavior rehearsed.
- [ ] Platform terms reread.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`anti-spam`](../skills/bots/anti-spam/SKILL.md) | Protect against abuse |
| [`bot-commands`](../skills/bots/bot-commands/SKILL.md) | Clear commands |
| [`bot-errors`](../skills/bots/bot-errors/SKILL.md) | Handle outages |
| [`bot-logging`](../skills/bots/bot-logging/SKILL.md) | Keep a useful trace |
| [`bot-menu`](../skills/bots/bot-menu/SKILL.md) | A starting menu |
| [`bot-testing`](../skills/bots/bot-testing/SKILL.md) | Test before publishing |
| [`bot-tone`](../skills/bots/bot-tone/SKILL.md) | A consistent personality |
| [`conversation-memory`](../skills/bots/conversation-memory/SKILL.md) | Keep context |
| [`discord-bot`](../skills/bots/discord-bot/SKILL.md) | A well-behaved Discord bot |
| [`telegram-bot`](../skills/bots/telegram-bot/SKILL.md) | A solid Telegram bot |
| [`webhook-handling`](../skills/bots/webhook-handling/SKILL.md) | Receive webhooks safely |
| [`whatsapp-bot`](../skills/bots/whatsapp-bot/SKILL.md) | Autonomous bot on its own number |
| [`whatsapp-limits`](../skills/bots/whatsapp-limits/SKILL.md) | Respect WhatsApp rules |
