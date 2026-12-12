# Example: erlang-security

## ❌ Avoid
list_to_atom(Input)

## ✅ Do
list_to_existing_atom(Input)
