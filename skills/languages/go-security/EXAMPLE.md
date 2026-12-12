# Example: go-security

## ❌ Avoid
db.Query("SELECT * FROM t WHERE id=" + id)

## ✅ Do
db.Query("SELECT * FROM t WHERE id = $1", id)
