# Example: clojure-security

## ❌ Avoid
(read-string input)

## ✅ Do
(clojure.edn/read-string input)
