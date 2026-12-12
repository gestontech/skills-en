# Example: python-security

## ❌ Avoid
pickle.loads(request.body)

## ✅ Do
json.loads(request.body) then validate
