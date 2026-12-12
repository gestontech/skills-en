# Checklist: rust-concurrency

Tick every item before calling the work done.

- [ ] Use threads or async with Send and Sync bounds
- [ ] Let the type system prevent data races and test with loom for tricky code
- [ ] Protect shared state or avoid sharing it
