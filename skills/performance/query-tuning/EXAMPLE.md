# Example: query-tuning

## ❌ Avoid
WHERE LOWER(email) = ? with no index

## ✅ Do
An index on email and a normalized stored value
