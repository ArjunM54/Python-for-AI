
student = []
for i in range(5):
    integer = int(input())
    student.append(integer)
    
print(student)
student.append(50)
print(student)
student.extend([60,70])
print(student)
student.insert(1,15)
print(student)
student.sort()
print(student)
student.pop()
print(student)
student.remove(15)
print(student)
student.clear()
print(student)