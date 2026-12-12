# Example: typescript-security

## ❌ Avoid
const user = body as User

## ✅ Do
const user = UserSchema.parse(body)
