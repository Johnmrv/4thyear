students = {}

def addStudent():
    while True:
        name = input("Enter student name: ").strip()

        exists = False

        for studentName in students:
            if studentName.lower() == name.lower():
                exists = True
                break

        if exists:
            print("Student name already exists. Please enter another name.")
        else:
            grade = float(input("Enter student grade: "))
            students[name] = grade
            print("Student record added successfully.")
            break


def updateStudent():
    name = input("Enter student name to update: ").strip()

    foundName = ""

    for studentName in students:
        if studentName.lower() == name.lower():
            foundName = studentName
            break

    if foundName:
        grade = float(input("Enter new grade: "))
        students[foundName] = grade
        print("Student grade updated successfully.")
    else:
        print("Student name not found.")


def computeStatistics():
    if len(students) == 0:
        print("No student records available.")
        return

    average = sum(students.values()) / len(students)

    highestGrade = max(students.values())
    lowestGrade = min(students.values())

    highestName = ""
    lowestName = ""

    for name, grade in students.items():
        if grade == highestGrade:
            highestName = name

        if grade == lowestGrade:
            lowestName = name

    return average, highestName, highestGrade, lowestName, lowestGrade


def displayRecords():
    if len(students) == 0:
        print("No student records available.")
        return

    print()
    print("========== STUDENT RECORDS ==========")

    for name, grade in students.items():
        print(f"Name: {name} | Grade: {grade:.2f}")

    print("=====================================")

while True:
    print()
    print("========== STUDENT MENU ==========")
    print("[1] Add Student")
    print("[2] Update Student Grade")
    print("[3] Show Class Statistics")
    print("[4] Display All Records")
    print("[5] Exit")

    choice = input("Enter your choice: ")

    match choice:

        case "1":
            print()
            addStudent()

        case "2":
            print()
            updateStudent()

        case "3":
            print()

            result = computeStatistics()

            if result:
                average, highestName, highestGrade, lowestName, lowestGrade = result

                print("========== CLASS STATISTICS ==========")
                print(f"Average Grade: {average:.2f}")
                print(f"Highest Grade: {highestGrade:.2f} - {highestName}")
                print(f"Lowest Grade: {lowestGrade:.2f} - {lowestName}")
                print("======================================")

        case "4":
            print()
            displayRecords()

        case "5":
            print()
            print("Program ended.")
            break

        case _:
            print()
            print("Invalid choice. Please try again.")










