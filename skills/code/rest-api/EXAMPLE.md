# Example: rest-api

## ❌ Avoid
POST /getUser with 200 for every error

## ✅ Do
GET /users/42 returning 404 when missing
