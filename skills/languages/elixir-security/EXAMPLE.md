# Example: elixir-security

## ❌ Avoid
String.to_atom(params["x"])

## ✅ Do
String.to_existing_atom or a map lookup
