event = {"cloudy", "sunny", "rainy", 12012005}
probability = [0.3, 0.4, 0.2, "something"]
items = []
for item in event:
    items.append(item)
probability_of_events = {
         (items [0]): probability [0],
         (items [1]): probability [1],
         (items [2]): probability [2],
         (items [3]): probability [3]
}
print(probability_of_events)
# x = input()
# y = False
# for item in event:
#     if x == item:
#        print(probability_of_events [x])