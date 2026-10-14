#Python Functions

info = {
    "name" : "juan",
    "age" : 25
}

for ind, item in enumerate(info.items(), start = 5):
    print(f"@{ind} - Key: {item[0]} Value: {item[1]}")

var = "hello"
for ind, char in enumerate(var):
    print(f"@{ind} - {char}")
print()

infoo = {
    1 : 2,
    2 : 5,
    3 : 7,
    4 : 10
}
print(max(infoo.values()))
print()
fruits  = {
    "apple" : 1,
    "mango" : 2,
    "banana" : 3,
    "cherry" : 4
}
print(max(fruits.keys()))

#Pow

print(2 ** 3)
print(pow(2, 3))

#Using if-else
##base = input("Enter the base: ")
##power = input("Enter the power: ")
##filBase = base.replace(".","").replace("-", "")
##filPower = power.replace(".", "").replace("-", "")
##if filBase.isnumeric() and filPower.isnumeric():
##    base = float(base)
##    power = float(power)
##    print(f"{pow(base, power):.2f}")
##else:
##    print("Only numeric values are allowed.")
##print()

#Sum
scores = {

    "score1" : 90,
    "score2" : 75,
    "score3" : 95
    }
print(sum(scores.values(), start = 100))
print()

#round
print(round(3.14159, 3))

###user defined function
##def greet(name, age):
##    if age.isnumeric():
##        if int(age) >= 18:
##            print(f"Hello, {name}! Great you are now in legal age")
##        else:
##            print(f"Hello, {name}! you need to be atleast 18 years old")
##    else:
##        print("Invalid input for age")
##
##name = input("Enter a name: ")
##age = input("Enter age: ")
##    
##greet(name, age)
print()
def compute(num1, num2):
    return num1 + num2, num1 - num2, num1 * num2


add, sub, mul = compute(5, 7)
print(add)
print(sub)
print(mul)
print()

#Keyword argument
def greet(**info):
        print(f"Name is {info['name']} taking {info['course']} degree.")

greet(name="mark", course="BSIT")



#user deifined

def count_passers(*grades):
    count = 0
    for grade in grades:
        if grade >= 75:
            count += 1
    return count
result = count_passers(80, 65, 90, 72, 88)
print("Number of passers:", result




















