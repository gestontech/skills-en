# Example: deserialization-safety

## ❌ Avoid
pickle.loads on a request body

## ✅ Do
json.loads then schema validation
