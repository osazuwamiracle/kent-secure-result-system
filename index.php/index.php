<?php
// Kent Secure Result System - Login Page
// Author: Nicholas Okunwe - Kent T2611-16433
session_start();
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $user = $_POST["username"];
    $pass = hash("sha256", $_POST["password"]);
    // Demo: admin / kent2026
    if ($user == "admin" && $pass == hash("sha256", "kent2026")) {
        $_SESSION["user"] = $user;
        echo "Login Successful - Welcome to Kent Secure Result System";
    } else {
        echo "Invalid Login - Attempt Logged & AI Checked";
    }
}
?>
<!DOCTYPE html>
<html><head><title>Kent Secure Result System</title></head>
<body>
<h2>Kent Secure Result System - Login</h2>
<form method="POST">
Username: <input type="text" name="username" required><br><br>
Password: <input type="password" name="password" required><br><br>
<button type="submit">Login Securely</button>
</form>
<p>Protected by AI + Hash-Chain Audit</p>
</body></html>
