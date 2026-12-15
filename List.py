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