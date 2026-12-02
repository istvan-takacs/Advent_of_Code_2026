pattern = "roygbv"
program = "obbvb"

marker = "r"
total_distance = 0
for letter in program:
    current_pos = pattern.index(marker)
    next_pos = pattern.index(letter)

    if next_pos > current_pos:
        distance_travelled = next_pos - current_pos
    elif next_pos == current_pos:
        distance_travelled = 6
    elif next_pos < current_pos:
        distance_travelled = 6 - (current_pos - next_pos)

    marker = letter
    print(distance_travelled)
    total_distance += distance_travelled

print(total_distance)
    
