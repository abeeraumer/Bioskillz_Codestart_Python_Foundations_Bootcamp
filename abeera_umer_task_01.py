"""
==============================================================
 BioSkillz CodeStart — Python Foundations | Batch 01
 Task 01: Variables, Data Types, Input, Operators & Typecasting
==============================================================

 Name     : Abeera Umer

 Save as  : yourname_task_01.py   (example: ali_task_01.py)
 Deadline : Friday, 20 November 2026, 9:00 PM (PKT)
 Submit   : Upload this file to YOUR OWN GitHub repository.

 How to use this file
 --------------------
 1. Write your code below each "# Your code here" line.
 2. Run the file in VS Code and check your output against
    the example output given with each task.
 3. Make sure the whole file runs without errors before
    you upload it.

 Stuck? Share a screenshot of your code and the error in the
 CodeStart discussion group. Mistakes are part of learning.

 Empowering Skills | Lead with Science
"""


# ==============================================================
# PART A: SESSION EXERCISES
#
# The exercise questions are in the Session 01 recording.
# Watch the video, note down Exercises 1, 2 and 3, and solve
# them here.
#
# Session 01 recording (YouTube playlist): https://youtube.com/playlist?list=PLOMPeCDSq-kc&si=uY9I27bFj8yUqc00
# ==============================================================

# --------------------------------------------------------------
# Exercise 1
# --------------------------------------------------------------

print(7 / 2)

print(7 // 2)

print("7" + "2")

print(type(7.0))

print(2 + 3 * 4 ** 2)

print(bool("0"))

# --------------------------------------------------------------
# Exercise 2
# --------------------------------------------------------------


name = input("Name: ")
print("Hello", name)

age = int(input("Age: "))
print("Next year: ", age + 1)
print("Done")

# --------------------------------------------------------------
# Exercise 3
# --------------------------------------------------------------

total_bill = int(input("Enter the amount"))
friends_paying = int(input("Enter the number"))
print("Amount per head:", total_bill // friends_paying)
print("Rupees left:", total_bill % friends_paying)

# ==============================================================
# PART B: TASKS
# ==============================================================

# --------------------------------------------------------------
# Task 1: Variables and Data Types
#
# Create four variables about yourself:
#   - your name   (string)
#   - your age    (integer)
#   - your height in metres (float)
#   - whether you are a student (boolean)
#
# Print each value along with its data type using type().
# Add at least one comment explaining your code.
#
# Example output:
#   Ali <class 'str'>
#   22 <class 'int'>
#   1.75 <class 'float'>
#   True <class 'bool'>
# --------------------------------------------------------------

Name = "Abeera Umer"
Age = 23
Height = 5.3
Is_student = True
# type() was used to show the type of value stored in the variable
print(Name, type(Name))
print(Age, type(Age))
print(Height, type(Height))
print(Is_student, type(Is_student))

# --------------------------------------------------------------
# Task 2: Temperature Converter (Input and Typecasting)
#
# Ask the user to enter a temperature in Celsius.
# Convert the input to a float, then calculate and print the
# temperature in Fahrenheit and in Kelvin.
#
#   Fahrenheit = (Celsius * 9 / 5) + 32
#   Kelvin     = Celsius + 273.15
#
# Example output:
#   Enter temperature in Celsius: 37
#   Fahrenheit: 98.6
#   Kelvin: 310.15
# --------------------------------------------------------------

Celsius = float(input("Temperature in celsius"))
Fahrenheit = (Celsius * 9 / 5) + 32
Kelvin = Celsius * 273.15

print("temperature in fahrenheit is: ",Fahrenheit)
print("temperature in kelvin is: ",Kelvin)

# --------------------------------------------------------------
# Task 3: Simple Calculator (Arithmetic Operators)
#
# Ask the user to enter two numbers and convert them to floats.
# Print the result of each of these operations:
#   addition, subtraction, multiplication, division,
#   floor division, modulus and exponent (power)
#
# Example output:
#   Enter first number: 17
#   Enter second number: 5
#   Addition: 22.0
#   Subtraction: 12.0
#   Multiplication: 85.0
#   Division: 3.4
#   Floor division: 3.0
#   Modulus: 2.0
#   Power: 1419857.0
# --------------------------------------------------------------

Number_1 = float(input("Enter 1st number"))
Number_2 = float(input("Enter 2nd number"))

print("Addition", Number_1 + Number_2)
print("Subtraction", Number_1 - Number_2)
print("Multiplication", Number_1 * Number_2)
print("Division", Number_1 / Number_2)
print("Floor division", Number_1 // Number_2)
print("Modulus", Number_1 % Number_2)
print("Power", Number_1 ** Number_2)

# --------------------------------------------------------------
# Task 4: Savings Tracker (Assignment Operators)
#
# Start with a variable: savings = 1000
# Then update it step by step using assignment operators
# (+=, -=, *=), printing the new value after each step:
#   1. You receive 500 as a gift          (use +=)
#   2. You spend 300 on books             (use -=)
#   3. Your savings double by year end    (use *=)
#
# Example output:
#   Starting savings: 1000
#   After gift: 1500
#   After buying books: 1200
#   After doubling: 2400
# --------------------------------------------------------------

savings = 1000
print("Starting savings: ", savings)

savings += 500
print("After gift:", savings)

savings -= 300
print("After buying books:", savings)

savings *= 2
print("After doubling:", savings)

# --------------------------------------------------------------
# Task 5: Scholarship Check (Comparison and Logical Operators)
#
# A student qualifies for a scholarship if:
#   - their marks are 80 or more, AND
#   - their attendance is 75% or more
#
# Ask the user for their marks and attendance (convert both to
# integers). Then print True or False for each check below.
# Do not use if statements; use comparison and logical
# operators only.
#
# Example output:
#   Enter your marks: 85
#   Enter your attendance percentage: 70
#   Marks 80 or more: True
#   Attendance 75% or more: False
#   Qualifies for scholarship: False
# --------------------------------------------------------------

marks = int(input("Enter your marks"))
attendance = int(input("Enter your attendance"))

qualify_marks = marks >= 80
qualify_attendance = attendance >= 75
qualifies_for_scholarship = qualify_marks and qualify_attendance

print("Marks 80 or more: ", qualify_marks)
print("Attendance 75% or more:", qualify_attendance)
print("Qualifies for scholarship:", qualifies_for_scholarship)

# ==============================================================
# Before you submit, check that:
#   [ ] Your name is written at the top of this file
#   [ ] The file is saved as yourname_task_01.py
#   [ ] The whole file runs without errors
#   [ ] Your output matches the examples
# ==============================================================
