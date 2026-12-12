# Example: sql-security

## ❌ Avoid
SELECT * FROM users WHERE name = '" + name + "'

## ✅ Do
SELECT id FROM users WHERE name = $1
