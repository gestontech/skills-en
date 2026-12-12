# Example: xss-prevention

## ❌ Avoid
element.innerHTML = userComment

## ✅ Do
element.textContent = userComment
