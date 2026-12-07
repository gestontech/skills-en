# Example: elixir-security

## ❌ Avoid
String.to_atom(user_input)

## ✅ Do
String.to_existing_atom or a map
