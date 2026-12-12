# Example: zero-downtime-migrations

## ❌ Avoid
Rename a column in one deploy

## ✅ Do
Add the new column, copy data, switch code, drop the old one
