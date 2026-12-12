# Example: bash-security

## ❌ Avoid
rm -rf $dir/*

## ✅ Do
rm -rf -- "${dir:?}"/*
