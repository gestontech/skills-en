# Example: terraform-security

## ❌ Avoid
cidr_blocks = ["0.0.0.0/0"] on port 22

## ✅ Do
a specific CIDR range and secrets from a vault
