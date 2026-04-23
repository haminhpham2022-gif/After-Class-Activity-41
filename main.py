length = int(input("enter length of fibonacci sequence: "))
l = length
x = 0
y = 1
n = 0

while n < length:
    print(x)
    z = x + y
    x = y
    y = z
    n += 1