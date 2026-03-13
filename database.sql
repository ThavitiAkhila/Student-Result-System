CREATE DATABASE studentdb;

USE studentdb;

CREATE TABLE students (
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(50),
subject1 INT,
subject2 INT,
subject3 INT,
total INT,
grade VARCHAR(5)
);