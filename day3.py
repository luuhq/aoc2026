def count_squares(m):
    rows = len(m)
    cols = len(m[0])
    squares = 0

    for r in range(rows):
        for c in range(cols):
            if m[r][c] != '#':
                continue         

            max_size = max(rows, cols)
            for size in range(1, max_size):
                for b in range(size): # bent
                    b1 = b
                    b2 = size - b1

                    # walk the rotated square clockwise

                    if r+b1 >= rows or r+b1 < 0 or c+b2 >= cols or c+b2 < 0:
                        continue
                    if m[r+b1][c+b2] != '#':
                        continue
                    if r+b1+b2 >= rows or r+b1+b2 < 0 or c+b2-b1 >= cols or c+b2-b1 < 0:
                        continue
                    if m[r+b1+b2][c+b2-b1] != '#':
                        continue
                    if r+b1+b2-b1 >= rows or r+b1+b2-b1 <0 or c+b2-b1-b2 >= cols or c+b2-b1-b2 < 0:
                        continue
                    if m[r+b1+b2-b1][c+b2-b1-b2] != '#':
                        continue

                    print("found square at ({}, {})  ({}, {})  ({}, {})  ({}, {})".format(r, c, r+b1, c+b2, r+b1+b2, c+b2-b1, r+b1+b2-b1, c+b2-b1-b2))
                    squares += 1
    
    return squares


with open("day3.input.txt", "r") as file:
    m = []
    for line in file:
        line = line.strip()
        m.append(line)
    
    print("Number of squares:", count_squares(m))
