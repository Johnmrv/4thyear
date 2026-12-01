###With init
##class Car:
##    category = "Sedan"
##    
##    def __init__(self, brand, model, year): #Parameters
##        self.brand = brand #Class attributes
##        self.model = model
##        self.year = year
##        self.available = True
##
##    def enroll(self, course = "N/A"):#Method
##        self.course = course
##        
##    def multiply (self, a, b):
##        return a + b
##    def add(self, a, b):
##        return 
##        
##    def display_info(self):
##        print(f"{self.year} {self.brand} {self.model}")
##
##
##self1 = Car("Toyota", "Supra", 2001)
##self2 = Car("Honda", "Civic", 1999)
##self1.enroll("example")
##self2.enroll()
##self1.available = False
##self1.rl = 1990
##print(self1.rl)
##try:
##    print(self2.rl)
##except AttributeError:
##    print("Error")
##
##self1.display_info()
##print(self2.course)
##
###Without init
##class Person:
##    def __init__(self, name, age):
##        self.name = name.upper()
##        self.age = age
##
##    def __str__(self):
##        name = self.name.upper()
##        return f"{name} {self.age}"
##
##p1 = Person("Tobias", 36)
##print(p1)
##print(p1.name)
##print()
##print()
##print()
##print()
##
##
##class BankAccount:
##    def __init__(self, owner, balance):
##        self.owner = owner
##        self.__balance = balance
##    def deposit(self, amount):
##        self.__balance += amount
##    def __withdraw(self, withdraw):
##        
##        self.__balance -= withdraw
##
##    def check_bal(self):
##        print(f"{self.balance}")
##
##
##        
##
##    def __str__(self):
##        return f"Current balance: {self.owner} {self.__balance} "
##
##
##b1 = BankAccount("John", 2500)
##b1._BankAccount__balance
##
##b1._BankAccount__withdraw(100)
##
##print(b1)

##while True:
##    choice = input("""
##    1. Deposit
##    2. Withdraw
##    3. Check balance
##    4. Exit
##    """)
##
##
##    if choice == "1":
##        try:
##            amount = int(input("Enter deposit amount: "))
##
##            b1.deposit(amount)
##        except (TypeError, ValueError, RuntimeError) as e:
##            print(e)
##    elif choice == "2":
##        try:
##            withdraw = int(input("Enter withdraw amount: "))
##            if withdraw > b1.balance and withdraw <= 0:
##                print("Withdraw amount must not exceed the balance and not negative.")
##            else:
##                b1.withdraw(withdraw)
##
##                
##        except (TypeError, ValueError, RuntimeError) as e:
##            print(e)
##
##    elif choice == "3":
##        try:
##            
##            b1.check_bal()
##        except (TypeError, ValueError, RuntimeError) as e:
##            print(e)
##
##    elif choice == "4":
##        break
##    else:
##        print("MAlii")
class Calculator:
    def multiply(self, a=1, b=1, *args):
        result = a * b
        for num in args:
            result *= num
        return result
calc = Calculator()
print(calc.multiply())            
print(calc.multiply(4))           
print(calc.multiply(2, 3,4))

class Animal:
    def sound(self):
        return "Some sound."

class Dog(Animal):
    def sound(self):
        return "Bark!"

class Cat(Animal):
    def sound(self):
        return "Meow!"

animals = [Dog(), Cat(), Animal()]
for a in animals:
    print(a.sound())

class Shape:
    def area():
        pass
class Square(Shape):
    def area(self,side):
        return side * side

class Circle(Shape):
    def area(self,rad):
        return rad * 3.14*2

sq = Square()
ci = Circle()
print(sq.area(5))
print(ci.area(7))




















