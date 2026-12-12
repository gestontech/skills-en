# Checklist: matlab-concurrency

Tick every item before calling the work done.

- [ ] Use parfor and parfeval where loops are independent
- [ ] Avoid shared state between workers
- [ ] Protect shared state or avoid sharing it
