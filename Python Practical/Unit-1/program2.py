# Unit 1 - Question 1.3
# Student Gradebook using Tuples

students = []

for i in range(2):
    print("\nEnter details for Student", i + 1)

    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")

    marks = []
    for j in range(4):
        m = float(input("Enter marks for Subject " + str(j + 1) + ": "))
        marks.append(m)

    students.append((roll, name, tuple(marks)))

students = tuple(students)

print("\n========== STUDENT REPORT ==========")

results = []

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4

    if percentage >= 80:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    results.append((name, percentage))

    print("\nRoll Number:", roll)
    print("Name:", name)
    print("Marks:", marks)
    print("Total Marks:", total)
    print("Percentage:", percentage, "%")
    print("Grade:", grade)

topper = max(results, key=lambda x: x[1])
lowest = min(results, key=lambda x: x[1])

print("\n========== PERFORMANCE ==========")
print("Topper:", topper)
print("Lowest Scorer:", lowest)

print("\n========== SUBJECT AVERAGES ==========")

for i in range(4):
    avg = sum(s[2][i] for s in students) / 2
    print("Subject", i + 1, "Average:", avg)

passed = sum(
    all(mark >= 40 for mark in s[2])
    for s in students
)

print("\nStudents Passing All Subjects:", passed)

ranking = tuple(sorted(results, key=lambda x: x[1], reverse=True))

print("\n========== STUDENT RANKING ==========")
for rank, student in enumerate(ranking, start=1):
    print(rank, student[0], "-", student[1], "%")
