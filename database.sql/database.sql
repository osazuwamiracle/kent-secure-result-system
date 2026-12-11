-- Kent Secure Result System - Database
-- Author: Nicholas Okunwe - Kent T2611-16433

CREATE DATABASE IF NOT EXISTS kent_secure_results;
USE kent_secure_results;

CREATE TABLE students (
  id INT AUTO_INCREMENT PRIMARY KEY,
  student_id VARCHAR(20) UNIQUE NOT NULL,
  full_name VARCHAR(100) NOT NULL,
  email VARCHAR(100) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL
);

CREATE TABLE results (
  id INT AUTO_INCREMENT PRIMARY KEY,
  student_id VARCHAR(20) NOT NULL,
  course_code VARCHAR(20) NOT NULL,
  score DECIMAL(5,2) NOT NULL,
  grade VARCHAR(5),
  prev_hash VARCHAR(64),
  record_hash VARCHAR(64) NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE audit_log (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id VARCHAR(20),
  action VARCHAR(100),
  ip_address VARCHAR(45),
  is_anomaly BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
