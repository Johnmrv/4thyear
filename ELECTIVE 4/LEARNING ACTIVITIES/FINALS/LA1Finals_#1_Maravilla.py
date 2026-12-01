from datetime import datetime, date

today = date.today()

while True:
    user_input = input("Enter your birthday (YYYY-MM-DD): ")

    try:
        birth_date = datetime.strptime(user_input, "%Y-%m-%d").date()
        if birth_date > today:
            print("Error: Birthday cannot be in the Future. Try again")
            print()
            continue
        break
    
    except (ValueError, RuntimeError) as e:
        print(f"An error occurred: {e}")
        
format_date = birth_date.strftime("%A, %B %d, %Y")
day_of_week = birth_date.strftime("%A")
t_days = (today - birth_date).days

age = today.year - birth_date.year
if(today.month, today.day) < (birth_date.month, birth_date.day):
    age -= 1
            
print()
print("Formatted Date: ", format_date)
print("Age in years: ", age)
print("Total days since born: ", t_days)
print("Day of the week born: ", day_of_week)





