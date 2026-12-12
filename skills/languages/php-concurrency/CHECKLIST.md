# Checklist: php-concurrency

Tick every item before calling the work done.

- [ ] Use queues or workers for long tasks instead of threads
- [ ] Avoid shared state between requests and use atomic operations in storage
- [ ] Protect shared state or avoid sharing it
