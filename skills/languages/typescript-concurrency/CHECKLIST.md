# Checklist: typescript-concurrency

Tick every item before calling the work done.

- [ ] Await every promise and use AbortController to cancel work
- [ ] Avoid shared mutable state across async callbacks
- [ ] Protect shared state or avoid sharing it
