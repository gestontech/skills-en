# Example: swift-security

## ❌ Avoid
UserDefaults.standard.set(token, forKey: "token")

## ✅ Do
Keychain item for the token
