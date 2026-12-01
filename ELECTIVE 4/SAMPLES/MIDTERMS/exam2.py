# Problem 1

students = {}


def addStudents():
    while True:
        name = input("Enter student name: ").strip()

        if name == "":
            print("Student name cannot be empty.")
            continue

        duplicate = False

        for extName in students:
            if extName.lower() == name.lower():
                print(f"WARNING: The name {name} already exists!")
                duplicate = True
                break

        if duplicate == False:
            break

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

    print("====== Update Student Records ======")
    name = input("Enter the name of the student you want to update: ")

    matchedName = None

    for extName in students:
        if extName.lower() == name.lower():
            matchedName = extName
            break

    if matchedName is None:
        print("Student is not on the list.")
        return

    oldGrades = students[matchedName]

    print(f"Name: {matchedName}")
    print(f"Current Grades: {oldGrades}")
    print("Enter five new grades.")

    grades = []

    while len(grades) < 5:
        userInput = input(f"Enter grade {len(grades) + 1}/5: ")

        try:
            grade = float(userInput)

            if grade < 0 or grade > 100:
                print("Enter grade from 0-100 only.")
                continue

            if grade.is_integer():
                grade = int(grade)

            grades.append(grade)

        except ValueError:
            print("Invalid input!")

    students[matchedName] = grades

    print(f"Successfully updated the grades of {matchedName}!")


def searchStudents():
    if len(students) == 0:
        print("No Records Found.")
        return

    print("====== Search Student Record ======")
    name = input("Enter student name to search: ")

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

    print("====== Delete Student Record ======")
    name = input("Enter student name to delete: ")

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

    confirm = input("Delete all records? (Y/N): ")

    if confirm.lower() == "y":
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
        print()
        print(f"{index}. {name}")
        print(f"Grades: {grades}")
        index += 1

    print()


def computeClass():
    if len(students) == 0:
        print("No Records Found.")
        return

    print("====== Class Statistics ======")

    studentAverages = {}

    for name, grades in students.items():
        average = sum(grades) / len(grades)
        studentAverages[name] = average

    highestAverage = max(studentAverages.values())
    lowestAverage = min(studentAverages.values())

    print("\n====== Student Averages ======")

    for name, average in studentAverages.items():
        print(f"{name}: {average:.2f}")

    print("\n====== Class Results ======")

    for name, average in studentAverages.items():
        if average == highestAverage:
            print(f"Highest Average: {name}, Average: {average:.2f}")

    for name, average in studentAverages.items():
        if average == lowestAverage:
            print(f"Lowest Average: {name}, Average: {average:.2f}")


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

    match choice:
        case "1":
            addStudents()
        case "2":
            updateStudents()
        case "3":
            computeClass()
        case "4":
            displayRecords()
        case "5":
            searchStudents()
        case "6":
            deleteStudents()
        case "7":
            deleteAllRecords()
        case "8":
            problem2()
        case "9":
            print("Program Ended.")
            break
        case _:
            print("Invalid Entry!")

    print()
