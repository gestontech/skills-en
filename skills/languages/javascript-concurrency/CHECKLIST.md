# Checklist: javascript-concurrency

Tick every item before calling the work done.

- [ ] Never block the event loop and await every promise
- [ ] Avoid shared mutable state across async callbacks
- [ ] Protect shared state or avoid sharing it
