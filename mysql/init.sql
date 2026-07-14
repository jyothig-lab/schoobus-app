CREATE DATABASE IF NOT EXISTS school_db;

USE school_db;

CREATE TABLE students (

id INT AUTO_INCREMENT PRIMARY KEY,

student_name VARCHAR(100),

class VARCHAR(20),

bus_number VARCHAR(20),

driver_name VARCHAR(100)

);

INSERT INTO students(student_name,class,bus_number,driver_name)
VALUES

('Rahul','5A','Bus-12','SUBBARAO'),

('Priya','6B','Bus-10','VENKAT'),

('Arjun','7C','Bus-5','RAJESH');