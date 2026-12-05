pattern = "roygbv"

def distance(a, b):
    d = (pattern.index(b) - pattern.index(a)) % 6
    return d or 6 # return 6 if d == 0

def distance_counter(program):
    counts = {}
    for c in program:
        counts[c] = counts.get(c, 0) + 1

    marker = "r"
    total = 0
    for _ in range(len(program)):
        best = max([c for c in counts if counts[c] > 0], key=lambda c: distance(marker, c))
        total += distance(marker, best)
        counts.get(best) -= 1
        marker = best
    return total

program = "vrvbvg"
print(distance_counter(program))