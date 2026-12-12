# Example: solidity-security

## ❌ Avoid
msg.sender.call{value: x}("") before updating state

## ✅ Do
Update state first, then transfer
