from functools import reduce

number = [1,2,3,4,5]

result1 = reduce(lambda a,b:a+b ,number)

print(result1)

result2 = reduce(lambda a,b:a*b,number)

print(result2)

nums = [10, 50, 30, 90, 20]

result3 = f"max: {reduce(lambda a,b: a if a > b else b ,nums)}"

print(result3)