
# age calculator
# This program calculates the age of a person based on their birth date and the current date.

from datetime import datetime, date

#client's input
year = int(input("Enter your birth year: "))
month = int(input("Enter your birth month (1-12): "))
day = int(input("Enter your birth day (1-31): "))
print(" Date of birth:", year, month, day)
print("")

# current age
today = date.today()
age = today.year - year
# if birthday has not occurred yet this year, subtract one from age
if (today.month, today.day) < (month, day):
    age -= 1
# print the age
print(f"You are currently {age} years old.")