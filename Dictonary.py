student = {'name' : 'Sachin','age':25, 'courses':['Math','CompSci']}
print(student['courses'])
print(student['name'])
print(student.get('age'))
print(student.get('phone','Not Found'))


student['phone'] = '616-666-6666'
print(student.get('phone','Not Found'))

student.update({'name':'James','age':26})
print(student)

# student.pop('age')
del student['age']
print(student)

print(len(student))
print(f'{student.keys()} - {student.values()}')

for key in student:
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(key,value)