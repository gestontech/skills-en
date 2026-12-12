# Example: php-security

## ❌ Avoid
mysqli_query($c, "SELECT * FROM t WHERE id=$id")

## ✅ Do
$stmt = $pdo->prepare("SELECT * FROM t WHERE id = ?")
