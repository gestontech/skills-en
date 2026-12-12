# Example: docker-basics

## ❌ Avoid
FROM latest running as root with the secret baked in

## ✅ Do
Pinned slim image, non-root user, secrets from the environment
