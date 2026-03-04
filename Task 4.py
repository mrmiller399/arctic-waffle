import random
container = []
x = int(input())
for i in range (0, x):
    container.append(random.randint(-100, 100))
maximum = int(container [0])
minimum = int(container [0])
container = set(container)
for item in container:
    if item >= maximum:
        maximum = item
    elif item <= minimum:
        minimum =item
print(container)
print(maximum, minimum)