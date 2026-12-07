# Example: julia-security

## ❌ Avoid
eval(Meta.parse(input))

## ✅ Do
Parse with a safe parser
