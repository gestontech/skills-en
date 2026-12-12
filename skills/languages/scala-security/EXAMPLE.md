# Example: scala-security

## ❌ Avoid
sql"SELECT * FROM t WHERE id=$id" unchecked

## ✅ Do
a bound query parameter
