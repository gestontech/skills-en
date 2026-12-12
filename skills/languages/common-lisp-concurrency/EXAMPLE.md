# Example: common-lisp-concurrency

## ❌ Avoid
Share mutable state between tasks with no protection

## ✅ Do
Tasks that share nothing mutable, can be cancelled and pass a race check
