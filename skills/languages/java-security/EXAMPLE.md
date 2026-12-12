# Example: java-security

## ❌ Avoid
"SELECT * FROM t WHERE id=" + id

## ✅ Do
PreparedStatement with a bound parameter
