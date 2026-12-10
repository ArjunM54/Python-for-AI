students = [
    {"name": "Arjun", "marks": 85},
    {"name": "Kumar", "marks": 35},
    {"name": "Raj", "marks": 90},
    {"name": "Vijay", "marks": 25}
]

result1 = list(filter(
        lambda x:x["marks"]>=40,
        students))

print(result1)

result2 = list(map(lambda x: x["name"],students))

print(result2)

print(" ")
result3 = sorted(students, key = lambda x: x["marks"])

print(result3)