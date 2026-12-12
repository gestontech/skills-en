# Example: sql-querying

## ❌ Avoid
SELECT star on a table with 50 million rows

## ✅ Do
SELECT id, total FROM orders WHERE created_at >= ?
