import math as m
import random

# Задача 1
random.seed(3)
a = random.uniform(10, 90)
v0 = random.uniform(1, 100)
r = random.uniform(1, 100)
h = random.uniform(1, 100)
p = random.uniform(1, 100)
g = 9.8
t = r / (v0 * m.cos(m.radians(a)))
x = v0 * t * m.cos(m.radians(a))
y = v0 * t * m.sin(m.radians(a)) - (g * t**2) / 2
if h <= y <= h + p:
    print("Попадание")
elif y < h:
    print('Снаряд пролетел снизу цели')
else:
    print('Снаряд пролетел выше цели')

# Задача 2
x = float(input())
random.seed(1)
a = random.uniform(1, 10)
b = random.uniform(1, 100)
z = m.tan(b * x ** 3)
y = None
if x <= a:
    y = m.exp(a * x) - 3.5 * m.cos(z + b * x)
elif x <= b ** 3.5:
    y = a + m.log(abs(a + b * x)) - 2 * x
elif x > b ** 3.5:
    y = a + (m.cos(a + b * x * z)) ** 3.5
if y:
    print(y)
