names = []
grades = []
num = int(input("Enter the number of inputs: "))

while len(names) < num:
    name = input(f"Enter name {len(names) + 1}: ").strip()
    if not name:
        print("Name cannot be empty! Please enter a name.")
    elif name in names:
        print("Duplicate name! Please enter a different name.")
    else:
        grade = int(input(f"Enter grade for {name}: "))
        names.append(name)
        grades.append(grade)


name_set = set(names)
grade_set = set(grades)

with open("names.txt", "w") as file:
    for name in names:
        grade = grades[names.index(name)]
        file.write(f"Name: {name}\nGrade: {grade}\n")

        
