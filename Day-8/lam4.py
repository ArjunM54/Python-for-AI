#using sorted in lambda

numbers = [15,24,17,11,23,32,66]

result1 = sorted(numbers,key = lambda x : x%10 )

print(result1)