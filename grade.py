print("STUDENT GRADE CALCULATOR")

name = input("Enter student name: ")
marks = int(input("Enter marks: "))

if marks >= 90:
    grade = "A"
    result = "Excellent"
elif marks >= 75:
    grade = "B"
    result = "Very Good"
elif marks >= 50:
    grade = "C"
    result = "Pass"
else:
    grade = "F"
    result = "Fail"

print("\nSTUDENT DETAILS")
print("Name:", name)
print("Marks:", marks)
print("Grade:", grade)
print("Result:",result)