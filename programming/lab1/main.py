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
