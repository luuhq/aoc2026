CHARS = ['r', 'o', 'y', 'g', 'b', 'v']

def can_cost(bc, cost):
    for i in range(cost):
        if bc[i] == '?':
            continue
        
        j = i
        while j < len(bc):
            j += cost
            if j >= len(bc):
                continue

            if bc[j] != bc[i]:
                return False
    
    return True
        

def min_cost(bc):
    for cost in range(1, len(bc)+1):
        if can_cost(bc, cost):
            return cost
    return len(bc)



def special_case(bc):
    bc = list(set(bc))
    if len(bc) == 1:
        return True
    if len(bc) == 2 and (bc[0] == '?' or bc[1] == '?'):
        return True
    
    return False

def print_cost(bc, i):
    # print("calling bc", bc, "i", i)
    
    found = -1
    while i < len(bc):
        if bc[i] == '?':
            found = i
            break
        i += 1
    
    if found == -1:
        mc = min_cost(bc)
        return mc
    
    cost = 10000000
    for c in CHARS:
        bc[found] = c
        new_cost = print_cost(bc, found + 1)
        if new_cost < cost:
            cost = new_cost
    
    bc[found] = '?'

    return cost



with open("day4.input.txt", "r") as file:
    total = 0
    for barcode in file:
        barcode = list(barcode.strip())
        if special_case(barcode):
            total += 1
        else:
            cost = print_cost(barcode,0)
            print(barcode, "=", cost)
            total += cost
    
    print("total =", total)