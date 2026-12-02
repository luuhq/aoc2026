seen = {}

with open("day1.input.txt", "r", encoding="utf-8") as lines:
    for line in lines:
        line = line.strip()
        if line not in seen:
            seen[line] = 1
        else:
            seen[line] += 1

sorted = list(sorted(seen.items(), key=lambda item: item[1], reverse=True))
print(sorted)

print(int(sorted[0][0]) * int(sorted[1][0]) * int(sorted[2][0]))

print(int(sorted[-1][0]) * int(sorted[-2][0]) * int(sorted[-3][0]))