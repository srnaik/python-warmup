
language = 'Java'

if language == 'Python':
    print("Hello Python")
elif language == 'Java':
    print("Hello Java")
else:
    print("Hello World")

user = 'Admin'
logged_in = False

if user == 'Admin' and logged_in:
    print("Logged in")
else:
    print("Bad Credentials")

if not logged_in:
    print("Please Login")


a = [1,2,3]
b = [1,2,3]
print(a == b)
print(a is b)
print(id(a))
print(id(b))
print(b)


