students = {}



def computeAverage(grade1, grade2, grade3):
    return (grade1 + grade2 + grade3) / 3

studentCount = int(input("Enter how many students: "))

for i in range(studentCount):
    while True:
        try:
            name = input("Enter student name: ")
            if not name.isalpha():
                raise ValueError("Name should contain letters only.")
            break
        except ValueError as e:
            print("Invalid input:", e)

    grades = []

    for j in range(3):
        while True:
            try:
                grade = float(input(f"Enter grade {j + 1}: "))
                if grade < 0 or grade > 100:
                    raise ValueError("Grade must be between 0 and 100.")
                grades.append(grade)
                break

            except ValueError as e:
                print("Invalid input:", e)

    average = computeAverage(grades[0], grades[1], grades[2])

    if average >= 75:
        remark = "Pass"
    else:
        remark = "Fail"

    students[name] = {
        "Grade 1": grades[0],
        "Grade 2": grades[1],
        "Grade 3": grades[2],
        "Average": average,
        "Remark": remark
    }
print()
print("========== STUDENT RECORDS ==========")
for name, info in students.items():
    print()
    print("Name:", name)
    print("Grade 1:", info["Grade 1"])
    print("Grade 2:", info["Grade 2"])
    print("Grade 3:", info["Grade 3"])
    print("Average:", round(info["Average"], 2))
    print("Remark:", info["Remark"])
print("=====================================")











