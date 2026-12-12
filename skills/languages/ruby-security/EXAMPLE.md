# Example: ruby-security

## ❌ Avoid
system("convert " + filename)

## ✅ Do
system("convert", filename)
