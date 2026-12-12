# Example: objective-c-security

## ❌ Avoid
strcpy(buffer, input)

## ✅ Do
strlcpy with the buffer size
