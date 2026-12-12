# Example: rust-security

## ❌ Avoid
unsafe { ptr.add(n).read() } with no checks

## ✅ Do
A safe API with a bounds check
