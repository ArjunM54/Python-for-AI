#using map(function,iteratable)

#using def function

numbers = [2,4,6,8,10]

print("Using def function")
def divide(x):
    return x/2

result1 = list(map(divide,numbers))

print(result1)

#using lambda function

print("using lambda function")
result2 = list(map(lambda x: x/2,numbers))

print(result2)