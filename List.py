courses = ['History','Math','Physics','CompSci']
additional_courses = ['Education','Humanities']

print(courses)
print(len(courses))
print(courses[0])
print(courses[-1])
print(courses[0:2])

courses.append('Arts')
print(courses)

courses.insert(0,'Sociology')
print(courses)

courses.extend(additional_courses)
courses.reverse()
print(courses)
courses.sort()
print(courses)

courses.sort(reverse=True)
print(courses)

sorted_courses = sorted(courses)
print(sorted_courses)

nums = [1,2,3,4,5]
print(min(nums))
print(max(nums))
print(sum(nums))

print(max(sorted_courses))
print(courses.index('Arts'))
print('Arts' in courses)
print('Commerce' in courses)

for index, course in enumerate(courses, start=1):
    print(index, course)

courses_str = ','.join(courses)
print(courses_str)

# Immutable object
tuple_1 = ('History','Math','Physics','CompSci')
tuple_2 = tuple_1
print(tuple_2)
print(tuple_1)
print(tuple_2[0])

cs_courses = {'History','Math','Physics','CompSci'}
art_courses = {'History','Math','Art','Design'}
print(cs_courses)
print('Math' in cs_courses)
print(art_courses.intersection(cs_courses))
print(cs_courses.difference(cs_courses))
print(art_courses.union(cs_courses))