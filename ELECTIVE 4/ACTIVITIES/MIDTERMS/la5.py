students = {}

def addStudents():

    name = input("Enter student name: ").strip()

    for ext_name in students.keys():
        if ext_name.lower() == name.lower():
            print(f"The name {name} has already have a record.")
            return

    grades = []
    print("Please enter 5 grades")
    print()

    while len(grades) < 5:
        grade_num  = len(grades) + 1
        user_input = input(f"Enter grades {grade_num}: ")
        
        try:
            grade = float(user_input)
            if grade < 0 or grade > 100:
                print()
                print("Warning: Enter grade from 0-100 only.")

            if grade.is_integer():
                grades.append(int(grade))
            else:
                grades.append(grade)
        except ValueError:
            print("Invalid input")

    students[name] = grades
    print(f"The student {name} with grades: {grades}")



def displayStudents():
    if len(students) == 0:
        print()
        print("No Records Found!")
        print()
        return

    print("====== Student Records ======")

    index = 1

    for name, grades in students.items():
        highest = max(grades)
        lowest = min(grades)
        avg = sum(grades) / len(grades)
        round_avg = round(avg, 2)

        if round_avg.is_integer():
            round_avg = int(round_avg)

        print(f"{index}. {name}")
        print(f"Grade: {grades}")
        print(f"Highest: {highest}")
        print(f"Lowest: {lowest}")
        print(f"Average: {round_avg}")
        print()

        index += 1           
            
while True:
    print("====== Menu ======")
    print("[1] Add Students")
    print("[2] Display Stundents")
    print("[3] Exit")
    print()

    choice = input("Enter choice: ")

    match choice:
        case "1":
            addStudents()
        case "2":
            displayStudents()
        case "3":
            print("Program ended.")
            break
        case _:
            print("Invalid input")
