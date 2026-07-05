def calculate_grade(marks):

    if marks >= 80:
        return "A"

    elif marks >= 70:
        return "B"

    elif marks >= 60:
        return "C"

    elif marks >= 50:
        return "D"

    else:
        return "Fail"

name = input("Enter Student Name: ")

marks = int(input("Enter Marks: "))

grade = calculate_grade(marks)

print()

print("Student:", name)

print("Marks:", marks)

print("Grade:", grade)




      