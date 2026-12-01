import math

with open("day1_input.txt") as f:
    lines = [line.rstrip() for line in f]

counter = {}
for n in lines:
    counter[n] = counter.get(n, 0) + 1

# Get three most common elements
sorted_list = sorted(counter.items(), key=lambda item: item[1], reverse=True)[:3]
print(math.prod([int(t[0]) for t in sorted_list]))

# Get three least common elements
sorted_list = sorted(counter.items(), key=lambda item: item[1])[:3]
print(math.prod([int(t[0]) for t in sorted_list]))