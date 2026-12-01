# Problem 1

students = {}


def addStudents():
    name = input("Enter student name: ").strip()

    if name == "":
        print("Student name cannot be empty.")
        return

    for extName in students:
        if extName.lower() == name.lower():
            print(f"WARNING: The name {name} already exists!")
            return

    grades = []

    while len(grades) < 5:
        userInput = input(f"Enter grade {len(grades) + 1}/5: ")

        try:
            grade = float(userInput)
        except ValueError:
            print("Invalid input! Enter a number.")
            continue

        if not 0 <= grade <= 100:
            print("Enter grade from 0-100 only.")
            continue

        if grade.is_integer():
            grade = int(grade)

        grades.append(grade)

    students[name] = grades
    print(f"Student {name} with grades {grades} was added successfully!")


def updateStudents():
    if len(students) == 0:
        print("No Records Found.")
        return

    name = input("Enter the student name to update: ").strip()
    matchedName = None

    for extName in students:
        if extName.lower() == name.lower():
            matchedName = extName
            break

    if matchedName is None:
        print("Student is not on the list.")
        return

    print(f"Name: {matchedName}")
    print(f"Current Grades: {students[matchedName]}")
    print("Enter five new grades.")

    grades = []

    while len(grades) < 5:
        userInput = input(f"Enter grade {len(grades) + 1}/5: ")

        try:
            grade = float(userInput)
        except ValueError:
            print("Invalid input! Enter a number.")
            continue

        if not 0 <= grade <= 100:
            print("Enter grade from 0-100 only.")
            continue

        if grade.is_integer():
            grade = int(grade)

        grades.append(grade)

    students[matchedName] = grades
    print(f"Successfully updated the grades of {matchedName}!")


def searchStudents():
    if len(students) == 0:
        print("No Records Found.")
        return

    name = input("Enter student name to search: ").strip()

    for extName, grades in students.items():
        if extName.lower() == name.lower():
            print("Student Record Found!")
            print(f"Name: {extName}")
            print(f"Grades: {grades}")
            return

    print("Student is not on the list.")


def deleteStudents():
    if len(students) == 0:
        print("No Records Found.")
        return

    name = input("Enter student name to delete: ").strip()
    matchedName = None

    for extName in students:
        if extName.lower() == name.lower():
            matchedName = extName
            break

    if matchedName is None:
        print("Student is not on the list.")
        return

    del students[matchedName]
    print(f"Student {matchedName} was deleted successfully!")


def deleteAllRecords():
    if len(students) == 0:
        print("No Records Found.")
        return

    confirm = input("Delete all records? (Y/N): ").strip().lower()

    if confirm == "y":
        students.clear()
        print("All student records have been deleted.")
    else:
        print("Delete operation cancelled.")


def displayRecords():
    if len(students) == 0:
        print("No Records Found.")
        return

    print("====== Student Records ======")

    index = 1

    for name, grades in students.items():
        print(f"\n{index}. {name}")
        print(f"Grades: {grades}")
        index += 1

    print()


def computeClass():
    if len(students) == 0:
        print("No Records Found.")
        return

    allGrades = []

    for grades in students.values():
        for grade in grades:
            allGrades.append(grade)

    highest = max(allGrades)
    lowest = min(allGrades)
    average = sum(allGrades) / len(allGrades)

    print("====== Class Statistics ======")

    for name, grades in students.items():
        if highest in grades:
            print(f"Highest Score: Name: {name}, Grade: {highest}")

    for name, grades in students.items():
        if lowest in grades:
            print(f"Lowest Score: Name: {name}, Grade: {lowest}")

    print(f"Average: {average:.2f}")


def problem2():
    print("====== Problem 2 ======")

    try:
        n = int(input("n = "))
    except ValueError:
        print("Invalid input! Enter a whole number.")
        return

    o = 0

    while o <= n:
        if o == n:
            print(o)
        else:
            print(o, end=" ")

        o += 1


while True:
    print("===== Student Records =====")
    print("[1] Add Student Record")
    print("[2] Update Student Grades")
    print("[3] Compute Class Statistics")
    print("[4] Display All Records")
    print("[5] Search Student Record")
    print("[6] Delete Student Record")
    print("[7] Delete All Records")
    print("[8] Problem 2")
    print("[9] Exit")
    print()

    choice = input("Enter a choice: ")

    if choice == "1":
        addStudents()
    elif choice == "2":
        updateStudents()
    elif choice == "3":
        computeClass()
    elif choice == "4":
        displayRecords()
    elif choice == "5":
        searchStudents()
    elif choice == "6":
        deleteStudents()
    elif choice == "7":
        deleteAllRecords()
    elif choice == "8":
        problem2()
    elif choice == "9":
        print("Program Ended.")
        break
    else:
        print("Invalid Entry!")

    print()