# Example: sql-injection

## ❌ Avoid
"SELECT * FROM users WHERE id=" + id

## ✅ Do
db.query("SELECT * FROM users WHERE id = ?", [id])
