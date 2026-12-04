def can_cost(bc, cost):
    for i in range(cost):
        cur = bc[i]

        # find the letter that should match
        j = i
        while cur == '?' and j < len(bc):
            j += cost
            if j >= len(bc):
                continue
            cur = bc[j]
            if cur != '?':
                break
        
        if cur == '?':
            # any position can go here
            continue


        j = i
        while j < len(bc):
            j += cost
            if j >= len(bc):
                continue

            if bc[j] == '?':
                continue

            if bc[j] != cur:
                return False
    
    return True
        

def min_cost(bc):
    for cost in range(1, len(bc)+1):
        if can_cost(bc, cost):
            return cost
    return len(bc)


with open("day4.input.txt", "r") as file:
    total = 0
    for barcode in file:
        barcode = list(barcode.strip())
        
        cost = min_cost(barcode)
        # print(barcode, "=", cost)
        total += cost
    
    print("part 1 total =", total)

# part 2
with open("day4.input.txt", "r") as file:
    big_code = []
    for barcode in file:
        bc = list(barcode.strip())
        for c in bc:
            big_code.append(c)
        
    cost = min_cost(big_code)
    # print(barcode, "=", cost)
    
    print("part 2 =", cost)