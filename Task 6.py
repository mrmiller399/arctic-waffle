import math
def circles_area ():
    length = list(map(int, input().split()))
    print("initial length of the rectangle", length)
    width = list(map(int, input().split()))
    print("initial width of the rectangle", width)
    areas = []
    summ = float(0.0)
    mean = float(0.0)
    product = float(1.0)
    for i in range(0, len(length)):
        areas.append((((length[i])/2)**2 + ((width[i])/2)**2)*math.pi)
    print("areas", areas)
    for i in range(0, len(areas)):
        summ += float(areas[i])
    print("sum", summ)
    mean = summ/len(areas)
    print("mean", mean)
    sorted_areas = list(filter(lambda x: x<=1.1*mean, areas))
    print("sorted areas", sorted_areas)
    for i in range(0, len(sorted_areas)):
        product *= sorted_areas[i]
    print("product", product)
    result = product/len(length)
    return result
print("final result", circles_area())