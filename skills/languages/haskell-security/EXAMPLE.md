# Example: haskell-security

## ❌ Avoid
unsafePerformIO (readFile path)

## ✅ Do
a pure parser returning Either
