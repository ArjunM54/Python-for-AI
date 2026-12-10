from functools import reduce

students = [
    {"name": "Arjun", "marks": 85, "age": 20},
    {"name": "Kumar", "marks": 35, "age": 19},
    {"name": "Raj", "marks": 95, "age": 21},
    {"name": "Vijay", "marks": 25, "age": 20},
    {"name": "Manoj", "marks": 75, "age": 19}
]
print("mark more than 60")
more_60 = list(filter(lambda x:x["marks"]>60,students))
print(more_60)
print(" ")

print("Student names")
names = list(map(lambda x: x["name"]  ,students))
print(names)
print(" ")

print("Sort based on marks")
marksort = sorted(students,key = lambda x:x["marks"],reverse=False)
print(marksort)
print(" ")
