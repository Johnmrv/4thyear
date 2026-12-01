#Problem 1

students = {}


def addStudents():
    name = input("Enter student name: ")
    
    for ext_name in students.keys():
        if ext_name.lower() == name.lower():
            print(f"WARNING: The name {name} already exist!")
            name = input("Enter student name: ")

    grades = []

    while len(grades) < 1:
        user_input = input(f"Enter student grade: ")
        

        try:
            grade = float(user_input)     
                
            if grade < 0 or grade > 100:
                print(f"Enter grade from 0-100 only")
                continue

            if grade.is_integer():
                grades.append(int(grade))
            else:
                grades.append(grade)

        except ValueError:
            print("Invalid Input!")

        students[name] = grades
        print(f"Student {name} with grade {grades} was added succesfully!")

def updateStudents():
    if len(students) == 0:
        print("No Records Found.")
        print()
        return

    grades = []

    print("====== Update Student Records ======")
    name = input("Enter the name of the student you want to update: ")

    for ext_name, grade in students.items():
        if ext_name.lower() == name.lower():
            print("System found a match!")
            print()
            print(f"Name: {name}")
            print(f"Grade: {grade}")
            print("")
            old = grade
            user_input = input("Enter new grade for student {name}: ")

            try:
                grade = float(user_input)     
                    
                if grade < 0 or grade > 100:
                    print(f"Enter grade from 0-100 only")
                    continue

                if grade.is_integer():
                    grades.append(int(grade))
                else:
                    grades.append(grade)

            except ValueError:
                print("Invalid Input!")

            students[name] = grades
            print(f"Succesfully Updated! from grade: {old} to {user_input}")
        else:
            print("Student are not on the lists")
            

def displayRecords():
    if len(students) == 0:
        print("No Records Found.")
        print()
        return

    print("====== Student Records ======")

    index = 1
    for name, grades in students.items():
        print()
        print(f"{index}. {name}")
        print(f"Grade: {grades}")
        print("")
        index += 1

def computeClass():
    if len(students) == 0:
        print("No Records Found.")
        print()
        return
    print("====== Class Statistics ======")
    raw = []
    
    highest = max(students.values())
    lowest = min(students.values())
    
    for name, grades in students.items():
        raw.append(grades)
        if grades == highest:
            print(f"Highest Score: Name: {name}, Grade: {grades}")
        elif grades == lowest:
            print(f"Lowest Score: Name: {name}, Grade: {grades}")
    print(f"{raw}")
    print("Average: {avg}")
    
    
        

def problem2():
    print("====== Problem 2 ======")

    n = int(input(" n = "))
    o = 1

    while o < n:
        if o % 2 == 0:
            print(f"{o}", end = "")
        else:
            print(f"{o}")
        o += 1


    
while True:
    print("===== Student Records =====")
    print("[1] Add Student Record")
    print("[2] Update Student Grade")
    print("[3] Compute Class Statistics")
    print("[4] Display All Records")
    print("[5] Problem 2")
    print("[6] Exit")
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
            problem2()
        case "6":
            print("Program Ended.")
            
        case _:
            print("Invalid Entry!")











        
    
    
