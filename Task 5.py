def create_list (x,y,z):
    count = int(0)
    numbers = []
    if y>x and z<(y-x):
        if (y - x) % z == 0:
            for i in range (x,y+z,z):
                numbers.append(i)
            print("initial list:", numbers)
            count = len(list(filter(lambda n: n % 7 == 0, numbers)))
            print("count:", count)
        elif (y - x) % z != 0:
            for i in range (x,y,z):
                numbers.append(i)
            print("initial list:", numbers)
            count = len(list(filter(lambda n: n % 7 == 0, numbers)))
            print("count:", count)
        print ("length of the list:", len(numbers))
        l = len(numbers) // 2
        print("half length of the list:", l)
        if len(numbers) % 2 == 0:
            median = (numbers [l - 1] + numbers [l])/2
            print("median:", median)
        else:
            median = numbers[l]
            print("median:", median)
        result = count - median
        print("result:", result)
        if result < 0 :
            mirror = tuple(numbers)
            print("mirror:", mirror)
            for i in range (0,l):
                p = len(numbers) - 1 - i
                numbers[i] = mirror[p]
                numbers[p] = mirror[i]
            return numbers
        else:
            a = [result]
            print("a:", a)
            copy_numbers = a + numbers
            return copy_numbers
    else:
        print ("error")
print("input the minimum")
start = int(input())
print("input the maximum")
end = int(input())
print("input a step")
step = int(input())
print("final result:", create_list(start, end, step))