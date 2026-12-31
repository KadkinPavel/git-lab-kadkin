import random

# Задача 1
random.seed(3)
x1 = random.uniform(1, 10)
x2 = random.uniform(1, 10)
y1 = random.uniform(1, 10)
y2 = random.uniform(1, 10)
width = abs(x2 - x1)
height = abs(y2 - y1)

perimeter = 2 * (width + height)
area = width * height
print(perimeter, area)

# Задача 2
random.seed(3)
num = random.randint(100, 999)
print(num)
print(num % 10, (num // 10) % 10)
