# Example: ruby-error-handling

## ❌ Avoid
rescue Exception

## ✅ Do
rescue StandardError subclass
