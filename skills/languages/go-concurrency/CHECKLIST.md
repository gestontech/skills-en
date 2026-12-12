# Checklist: go-concurrency

Tick every item before calling the work done.

- [ ] Use goroutines with context for cancellation and channels for ownership
- [ ] Run tests with the race detector, go test -race
- [ ] Protect shared state or avoid sharing it
