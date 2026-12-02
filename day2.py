def position(way_point):
    # roygbv
    match way_point:
        case "r":
            return 0
        case "o":
            return 1
        case "y":
            return 2
        case "g":
            return 3
        case "b":
            return 4
        case "v":
            return 5


def dist(wp1, wp2):
    if wp1 == wp2:
        return 6
    
    d = position(wp2) - position(wp1)
    if d < 0:
        return d + 6
    
    return d


def day2(input):
    cur = "r"
    total_dist = 0
    for wp in input:
        total_dist += dist(cur, wp)
        cur = wp
    
    return total_dist

def day2_part2(input):
    count = {}
    for wp in input:
        if wp not in count:
            count[wp] = 1
        else:
            count[wp] += 1
    
    sorted = []
    for c in ["r", "v", "b", "g", "y", "o"]:
        if c not in count:
            continue
        for i in range(count[c]):
            sorted.append(c)
    
    return day2(sorted)

with open("day2.input.txt", "r") as file:
    content = file.read().strip()
    print("Total distance", day2_part2(content))


