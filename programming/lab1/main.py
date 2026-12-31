import math as m

# Задача 1
y = float(input())
x = float(input('введите x в радианах '))
s = 9.756 * (y ** 7) + 2 * m.tan(x)
print(s)

# Задача 2
n = float(input())
y = float(input('введите y в радианах '))
d = y ** 2 + ((0.5 * n + 4.8) / m.sin(y))
print(d)

# Задача 3
B = 7
x = int(input())
c = m.log10(abs(B))
a = (B + x)**3
y = c ** 2 + (abs(a))**0.5
print(c, a, y)

# Задача 4
X = 3.255
Y = 2.981
U = 125.331
V = 33.075
a = 0.5 * (X ** abs(Y - X) + Y ** (abs(X + Y)/2))
b = m.log10(U ** (1/3) + V ** 0.5 + 2)
print(a, b)
