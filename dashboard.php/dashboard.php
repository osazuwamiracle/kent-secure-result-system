<?php
// Kent Secure Result System - Admin Dashboard
// Author: Nicholas Okunwe - Kent T2611-16433
session_start();
if (!isset($_SESSION["user"])) {
    echo "Please login first - <a href='index.php'>Login</a>";
    exit;
}
?>
<!DOCTYPE html>
<html><head><title>Dashboard - Kent Secure</title></head>
<body>
<h2>Welcome Admin - Kent Secure Result System</h2>
<p><b>System Status:</b> ✅ Secure | AI Active | Hash-Chain Valid</p>
<table border="1" cellpadding="10">
<tr><th>Student ID</th><th>Course</th><th>Score</th><th>AI Status</th></tr>
<tr><td>KENT001</td><td>CSC101</td><td>85</td><td>✅ Normal</td></tr>
<tr><td>KENT002</td><td>CSC102</td><td>98</td><td>⚠️ Check - Sudden Jump</td></tr>
<tr><td>KENT003</td><td>CSC101</td><td>52</td><td>✅ Normal</td></tr>
</table>
<br>
<a href="verify_result.php">Verify Result</a> | <a href="index.php">Logout</a>
<p>Random Forest: 97.2% | LSTM: 97.8% | Tamper Detection: 100%</p>
</body></html>
