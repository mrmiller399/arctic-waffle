chances = {4, 5, 38, 56, 12, 9, 45, 7, 2, 6}
results = []
for item in chances:
    if item % 3 == 0:
        results.append(item * 4)
    else:
        results.append(item + 6)
print(results)