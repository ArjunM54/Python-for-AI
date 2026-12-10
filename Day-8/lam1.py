check = lambda x: f"{x} is even" if x%2==0 else f"{x} is odd"

print(check(10))
print(check(7))

grater = lambda x,y : x if x>y else y

print(grater(10,13))

area = lambda l,b : f"Area of rectangle: {l*b}"

print(area(5,3))

meter = lambda k: f"kilometer to meter : {k*1000}m"

print(meter(2))

numbers = [10, 60, 30, 80, 90, 20, 45]

graterthan = list(filter(lambda x: x>50, numbers))

print(graterthan)

names = ["Arjun", "Alexander", "Raj", "Kumar", "Christopher"]

shortnames = sorted(names ,key = lambda x: len(x))

print(shortnames)