import math

print(10+3)
print(10*3)
print(10/3)
print(10//3)
print(10%3)
print(10**3)
print(round(2.9))
print(round(2.6))
print(abs(-2.9))

print(math.ceil(2.9))


x = input("x: ")
print(type(x))
y = int(x)+1
print(f"x: {x}, y: {y}")

temprature = 35

if temprature > 30 :
    print("It's warm")
    print("Drink Water!!")
print("It's ok")

age = 22

message = "Eligible" if age >= 12 else "Not Eligible"
print(message)

# Logical Operators ->  'and' 'or' 'not'

high_income = True
good_credit = True
student = True


if high_income and good_credit:
    print("Eligible")
else:
    print("Not Eligible")

if high_income and good_credit and not student:
    print("Eligible For Loan")
else:
    print("Not Eligible For Loan")

# Chaining comparison operators (Age should be between 18 and 65)
if 18 <= age < 65:
    print("Eligible")

success = False
for number in range(1,4):
    print("Attempt",number, number * ".")
    if success:
        print("Success!")
        break
else:
    print("Attempted 3 times and failed.")

# Nested Loop
for x in range(5):
    for y in range(5):
        print(f"{x}, {y}")

#Iterables
print(type(range(5)))


def greet():
    print("Hi There")
    print("Welcome Abord")

greet()

def greet(first_name, last_name):
    print(f"Hi {first_name} {last_name}")
    print("Welcome Abord")

greet("Sachin", "Naik")

def get_greeting(name):
    return f"Hi {name}"

print(get_greeting("Sachin"))
