
# Week 1 Internship Assignment
# Student Marks and Grade Calculator

print("===== STUDENT MARKSHEET =====")

sub1 = float(input("Enter marks for Subject 1: "))
sub2 = float(input("Enter marks for Subject 2: "))
sub3 = float(input("Enter marks for Subject 3: "))
sub4 = float(input("Enter marks for Subject 4: "))
sub5 = float(input("Enter marks for Subject 5: "))

marks = [sub1, sub2, sub3, sub4, sub5]

if any(mark < 0 or mark > 100 for mark in marks):
    print("Error: Marks must be between 0 and 100.")

else:
    total = sum(marks)
    percentage = (total / 500) * 100

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "Fail"

    print("\n===== FINAL RESULT =====")
    print("Total Marks:", total, "/ 500")
    print("Percentage:", percentage, "%")
    print("Grade:", grade)
