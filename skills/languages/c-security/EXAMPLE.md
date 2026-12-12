# Example: c-security

## ❌ Avoid
gets(buf)

## ✅ Do
fgets(buf, sizeof buf, stdin)
