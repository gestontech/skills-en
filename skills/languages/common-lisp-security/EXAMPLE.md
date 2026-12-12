# Example: common-lisp-security

## ❌ Avoid
(read-from-string input)

## ✅ Do
(let ((*read-eval* nil)) (read-from-string input))
