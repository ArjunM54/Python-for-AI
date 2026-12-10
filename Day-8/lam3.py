#celsious to farenheat using map

celsius = [0,10,20,30,40]

print("celsious to farenheat using map")

result1 = list(map(lambda c:(9/5 * c)+32,celsius))

print(result1)

#for condition we use filter

numbers = [1,2,3,4,5,6,7,8,9,10]

print("using filter")

result2 = list(filter(lambda x : x%2!=0,numbers))

print(result2)
