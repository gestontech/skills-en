# Example: perl-security

## ❌ Avoid
open(FH, $file)

## ✅ Do
open(my $fh, '<', $file)
