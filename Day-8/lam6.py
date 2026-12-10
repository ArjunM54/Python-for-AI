student = {
    "Arjun":60,
    "Abishek":83,
    "Dharnee":17,
    "kavi":54
}

result = sorted(
    student.items(),
    key = lambda x:x[1]
)

print(result)
