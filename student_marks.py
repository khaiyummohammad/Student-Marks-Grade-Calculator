
# Student Marks and Grade Calculator
# Python Mini Project

print("===================================")
print("   STUDENT MARKS & GRADE CALCULATOR")
print("===================================")

# Student details
name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")

# Subjects
subjects = ["Python", "Mathematics", "DBMS", "Data Structures", "Computer Networks"]

marks = []
total = 0

# Enter marks
for subject in subjects:
    mark = float(input("Enter marks in " + subject + " (out of 100): "))
    marks.append(mark)
    total = total + mark

# Calculate percentage
percentage = total / len(subjects)

# Calculate grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

# Pass or Fail
if all(mark >= 35 for mark in marks):
    result = "PASS"
else:
    result = "FAIL"

# Display result
print("\n========== STUDENT RESULT ==========")
print("Student Name:", name)
print("Roll Number:", roll_no)

print("---------------------------------")

for i in range(len(subjects)):
    print(subjects[i], ":", marks[i])

print("---------------------------------")
print("Total Marks:", total, "/ 500")
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
print("Result:", result)
print("=================================")
