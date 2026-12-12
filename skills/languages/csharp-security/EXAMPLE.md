# Example: csharp-security

## ❌ Avoid
"SELECT * FROM t WHERE id=" + id

## ✅ Do
command.Parameters.AddWithValue("@id", id)
