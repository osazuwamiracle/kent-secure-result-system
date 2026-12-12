<?php
// Kent Secure Result System - Student Registration
// Author: Nicholas Okunwe - Kent T2611-16433
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $id = $_POST["student_id"];
    $name = $_POST["full_name"];
    $email = $_POST["email"];
    $pass = hash("sha256", $_POST["password"]);
    // In real system: Save to database.sql + Hash-Chain
    echo "Student $name ($id) Registered Securely - Hash: " . substr($pass, 0, 16) . "...";
}
?>
<!DOCTYPE html>
<html><head><title>Register - Kent Secure</title></head>
<body>
<h2>Kent Secure Result System - Register</h2>
<form method="POST">
Student ID: <input type="text" name="student_id" required><br><br>
Full Name: <input type="text" name="full_name" required><br><br>
Email: <input type="email" name="email" required><br><br>
Password: <input type="password" name="password" required><br><br>
<button type="submit">Register Securely</button>
</form>
<p><a href="index.php">Already have account? Login</a></p>
</body></html>
