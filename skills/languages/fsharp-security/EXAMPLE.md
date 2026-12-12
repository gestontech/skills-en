# Example: fsharp-security

## ❌ Avoid
sprintf "SELECT * FROM t WHERE id=%s" id

## ✅ Do
a command with a bound parameter
