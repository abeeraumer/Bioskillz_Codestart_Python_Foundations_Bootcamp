"""
==============================================================
 BioSkillz CodeStart — Python Foundations | Batch 01
 Task 02: Strings & Conditional Statements
==============================================================

 Name     : Abeera Umer

 Save as  : yourname_task_02.py   (example: ali_task_02.py)
 Deadline : Friday, 20 November 2026, 9:00 PM (PKT)
 Submit   : Upload this file to YOUR OWN GitHub repository.

 How to use this file
 --------------------
 1. Write your code below each "# Your code here" line.
 2. Run the file in VS Code and check your output against
    the example output given with each task.
 3. Make sure the whole file runs without errors before
    you upload it.

 Tip: These tasks also use what you learned in Session 01,
 such as input(), typecasting and operators.

 Stuck? Share a screenshot of your code and the error in the
 CodeStart discussion group. Mistakes are part of learning.

 Empowering Skills | Lead with Science
"""


# ==============================================================
# PART A: SESSION EXERCISES
#
# The exercise questions are in the Session 02 recording.
# Watch the video, note down Exercises 1, 2 and 3, and solve
# them here.
#
# Session 02 recording (YouTube playlist): https://youtube.com/playlist?list=PLOMPeCDSq-kc&si=uY9I27bFj8yUqc00
# ==============================================================

# --------------------------------------------------------------
# Exercise 1
# --------------------------------------------------------------

# Your code here

print("Python"[1:4]) # output = yth

print("Banana".count("an")) # output = 2

print("Hello"[-1]) # output = o

print("Zebra" > "Apple") # output = True, ASCII values are compared value by value

print(5 > 3 and 2 > 4) # output = False, for AND operator both values must be true simultaneously

print(not "") # output = True, empty string should give false but not operator flips the outcome and we get true

# --------------------------------------------------------------
# Exercise 2
# --------------------------------------------------------------

# Your code here

marks = int(input("Marks: "))

if marks >= 50: #SyntaxError
    print("Pass")
else:
    print("Fail") #IndentationError

answer = input("Again? ")

if answer == "yes": #SyntaxError and python is case-sensitive so, "Yes" and "yes" are not the same. A logical error arises 
    print("Restarting...").m

# --------------------------------------------------------------
# Exercise 3
# --------------------------------------------------------------

# Your code here

studentName = input("Please Enter your name: ").strip().title() # .strip() function removes leading and trailing spaces, .title() uppercases 1st letter of each word
studentMarks_str = input("Please enter your marks (0-100): ")

# check whether the string has digits in it or not
if not studentMarks_str.isdigit(): 
  print("Error: Please input a valid value (0-100).")
else:
  studentMarks = int(studentMarks_str) # type casts str -> int 
  print(f"Student name: {studentName}") # prints using fString
  print(f"Marks (0-100): {studentMarks}")


if studentMarks > 100: # only triggers when input marks are over 100 
  print("Marks must be (0-100)")
elif studentMarks >= 90:
  print(f"{studentName} scored {studentMarks}/100 -> Grade A")
elif studentMarks >= 80:
  print(f"{studentName} scored {studentMarks}/100 -> Grade B")
elif studentMarks >= 70:
  print(f"{studentName} scored {studentMarks}/100 -> Grade C")
elif studentMarks >= 50:
  print(f"{studentName} scored {studentMarks}/100 -> Grade D")
else:
  print(f"{studentName} scored {studentMarks}/100 -> Grade F")

# ==============================================================
# PART B: TASKS
# ==============================================================

# --------------------------------------------------------------
# Task 1: Name Formatter (String Methods)
#
# Ask the user to enter their full name. Then print:
#   - the name in uppercase          (use upper())
#   - the name in lowercase          (use lower())
#   - the name in title case         (use title())
#   - the total number of characters, including spaces (use len())
#   - how many times the letter "a" appears (use count())
#
# Example output:
#   Enter your full name: ayesha khan
#   Uppercase: AYESHA KHAN
#   Lowercase: ayesha khan
#   Title case: Ayesha Khan
#   Total characters: 11
#   Number of 'a': 3
# --------------------------------------------------------------

Name = input("Enter your full name:")
print("Uppercase: ", Name.upper())
print("Lowercase: ", Name.lower())
print("Title case: ", Name.title())
print("Total characters:", len(Name))
print("Number of 'a': ", Name.lower().count("a"))

# --------------------------------------------------------------
# Task 2: Email Breakdown (Indexing and Slicing)
#
# Ask the user to enter an email address. Then print:
#   - the first character               (use indexing)
#   - the last character                (use negative indexing)
#   - the position of "@"               (use find())
#   - the username, the part before "@" (use slicing)
#   - the domain, the part after "@"    (use slicing)
#   - whether it is a Gmail address     (use endswith())
#
# Hint: Save the position of "@" in a variable first, then use
# it inside your slices.
#
# Example output:
#   Enter your email: ali.khan@gmail.com
#   First character: a
#   Last character: m
#   Position of @: 8
#   Username: ali.khan
#   Domain: gmail.com
#   Gmail address: True
# --------------------------------------------------------------

Email = input("enter email")
First_character = Email[0]
Last_character = Email[-1]
Position_A = Email.find("@")
User_name = Email[:Position_A]
Domain = Email[Position_A +1:]
Gmail = Email.endswith("gmail.com")

print("First_character:", First_character)
print("Last_character:", Last_character)
print("Position of @:", Position_A)
print("Username:", User_name)
print("Domain:", Domain)
print("Gmail address:", Gmail)

# --------------------------------------------------------------
# Task 3: Report Card (f-strings and Typecasting)
#
# Ask the user for their name and their marks in three
# subjects, each out of 100. Convert the marks to floats.
# Calculate the total and the percentage, then print a short
# report using f-strings. Show the percentage with exactly
# 2 decimal places.
#
#   Percentage = (Total / 300) * 100
#
# Hint: {percentage:.2f} shows a number with 2 decimal places.
#
# Example output:
#   Enter your name: Sara
#   Enter marks for Subject 1: 78
#   Enter marks for Subject 2: 85.5
#   Enter marks for Subject 3: 90
#   ----- Report Card -----
#   Name: Sara
#   Total: 253.5 out of 300
#   Percentage: 84.50%
# --------------------------------------------------------------

User_name = input("Enter name:")
Sub_1 = float(input("Enter marks"))
Sub_2 = float(input("Enter marks"))
Sub_3 = float(input("Enter marks"))

Achieved_marks = Sub_1 + Sub_2 + Sub_3
Total_marks = 300
Percentage = (Achieved_marks / Total_marks) * 100

print("----- Report Card -----")
print(f"Name: {User_name} \nTotal: {Achieved_marks} out of {Total_marks} \nPercentage: {Percentage:.2f}%")


# --------------------------------------------------------------
# Task 4: Grade Calculator (if, elif and else)
#
# Ask the user to enter their marks (0 to 100) and convert them
# to an integer. Print their grade using this scale:
#
#   85 to 100  ->  A
#   70 to 84   ->  B
#   55 to 69   ->  C
#   40 to 54   ->  D
#   0 to 39    ->  F
#
# If the marks are below 0 or above 100, print "Invalid marks".
#
# Hint: Check for invalid marks first.
#
# Example output 1:
#   Enter your marks: 72
#   Grade: B
#
# Example output 2:
#   Enter your marks: 105
#   Invalid marks
# --------------------------------------------------------------

Marks = int(input("Enter marks (0-100):"))

if Marks > 100 or Marks < 0:
    print("Invalid marks")
elif 85 <= Marks <= 100:
    Grade = "A"
    print("Grade", Grade)
elif 70 <= Marks <= 84:
    Grade = "B"
    print("Grade", Grade) 
elif 55 <= Marks <= 69:
    Grade = "C"  
    print("Grade", Grade)
elif 40 <= Marks <= 54:
    Grade = "D"
    print("Grade", Grade)
else:
    Grade = "F"
    print("Grade", Grade)

# --------------------------------------------------------------
# Task 5: Login Checker (Nested Conditions)
#
# The correct login details are:
#   username: codestart
#   password: python123
#
# Ask the user for a username and a password.
#   - The username should NOT be case-sensitive, and extra
#     spaces should be ignored. (Use strip() and lower().)
#   - The password IS case-sensitive.
#
# Use a nested if statement:
#   - If the username is correct, check the password:
#       correct password -> "Login successful. Welcome to CodeStart!"
#       wrong password   -> "Incorrect password. Please try again."
#   - If the username is wrong -> "Username not found."
#
# Example output 1:
#   Enter username:   CodeStart
#   Enter password: python123
#   Login successful. Welcome to CodeStart!
#
# Example output 2:
#   Enter username: codestart
#   Enter password: Python123
#   Incorrect password. Please try again.
#
# Example output 3:
#   Enter username: student
#   Enter password: python123
#   Username not found.
# --------------------------------------------------------------

# Your code here

correct_username = "codestart"
correct_password = "python123"

username = input("Enter username: ").strip().lower()
password = input("Enter password: ")

if username == correct_username:
  if password == correct_password:
    print("Login successful. Welcome to CodeStart!")
  else:
    print("Incorrect password. Please try again.")
else:
  print("Username not found.")

# ==============================================================
# Before you submit, check that:
#   [ ] Your name is written at the top of this file
#   [ ] The file is saved as yourname_task_02.py
#   [ ] The whole file runs without errors
#   [ ] Your output matches the examples
# ==============================================================
