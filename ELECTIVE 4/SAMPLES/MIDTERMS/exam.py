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

    while True:
        userInput = input("Enter student grade: ").strip()

        try:
            grade = float(userInput)

            if grade < 0 or grade > 100:
                print("Enter grade from 0-100 only.")
                continue

            if grade.is_integer():
                grade = int(grade)

            students[name] = grade

            print(f"Student {name} with grade {grade} was added successfully!")
            break

        except ValueError:
            print("Invalid input!")


def updateStudents():
    if len(students) == 0:
        print("No Records Found.")
        return

    print("====== Update Student Records ======")
    name = input("Enter the name of the student you want to update: ").strip()

    matchedName = None

    for extName in students:
        if extName.lower() == name.lower():
            matchedName = extName
            break

    if matchedName is None:
        print("Student is not on the list.")
        return

    oldGrade = students[matchedName]

    print("System found a match!")
    print(f"Name: {matchedName}")
    print(f"Grade: {oldGrade}")

    while True:
        userInput = input(f"Enter new grade for student {matchedName}: ").strip()

        try:
            grade = float(userInput)

            if grade < 0 or grade > 100:
                print("Enter grade from 0-100 only.")
                continue

            if grade.is_integer():
                grade = int(grade)

            students[matchedName] = grade

            print(f"Successfully updated from grade: {oldGrade} to {grade}")
            break

        except ValueError:
            print("Invalid input!")


def searchStudents():
    if len(students) == 0:
        print("No Records Found.")
        return

    print("====== Search Student Record ======")
    name = input("Enter student name to search: ").strip()

    for extName, grade in students.items():
        if extName.lower() == name.lower():
            print("Student Record Found!")
            print(f"Name: {extName}")
            print(f"Grade: {grade}")
            return

    print("Student is not on the list.")


def deleteStudents():
    if len(students) == 0:
        print("No Records Found.")
        return

    print("====== Delete Student Record ======")
    name = input("Enter student name to delete: ").strip()

    target_key = None
    for extName in students:
        if extName.lower() == name.lower():
            target_key = extName
            break

    if target_key:
        del students[target_key]
        print(f"Student {target_key} was deleted successfully!")
    else:
        print("Student is not on the list.")


def deleteAllRecords():
    if len(students) == 0:
        print("No Records Found.")
        return

    confirm = input("Are you sure you want to delete all records? (Y/N): ").strip()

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

    for name, grade in students.items():
        print()
        print(f"{index}. {name}")
        print(f"Grade: {grade}")
        index += 1

    print()


def computeClass():
    if len(students) == 0:
        print("No Records Found.")
        return

    print("====== Class Statistics ======")

    grades = list(students.values())
    highest = max(grades)
    lowest = min(grades)
    average = sum(grades) / len(grades)

    if highest == lowest:
        print(f"All students have the same grade: {highest}")
    else:
        for name, grade in students.items():
            if grade == highest:
                print(f"Highest Score: Name: {name}, Grade: {grade}")

        for name, grade in students.items():
            if grade == lowest:
                print(f"Lowest Score: Name: {name}, Grade: {grade}")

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
    print("[2] Update Student Grade")
    print("[3] Compute Class Statistics")
    print("[4] Display All Records")
    print("[5] Search Student Record")
    print("[6] Delete Student Record")
    print("[7] Delete All Records")
    print("[8] Problem 2")
    print("[9] Exit")
    print()

    choice = input("Enter a choice: ").strip()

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