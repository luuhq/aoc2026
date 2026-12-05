def _bksp(x):
    return x // 10

def _num(x, y):
    return x * 10 + y

def _div(x, y):
    return x // y

def _mul(x, y):
    return x * y

def _rep(x, y, z):
    return int(str(x).replace(y, z))

def _oct(x):
    return int(oct(x)[2:])


# [bksp] [2] [9] [0->4] [*9] [/2] [oct] [*6] [1->9]
BUTTONS = [
    _bksp,
    lambda x: _num(x, 2),
    lambda x: _num(x, 9),
    lambda x: _rep(x, '0', '4'),
    lambda x: _mul(x, 9),
    lambda x: _div(x, 2),
    lambda x: _oct(x),
    lambda x: _mul(x, 6),
    lambda x: _rep(x, '1', '9'),
]


def part1():
    total = 0
    seen = set()
    for btn1 in BUTTONS:
        for btn2 in BUTTONS:
            for btn3 in BUTTONS:
                n = btn3(btn2(btn1(0)))
                if n not in seen:
                    seen.add(n)
                    total += n

    print("part1=", total)


def part2():
    total = 0
    seen = set()
    stack = [0]

    while stack:
        n = stack.pop()
        for btn in BUTTONS:
            m = btn(n)
            if m > 9999:
                continue
            
            if m not in seen:
                seen.add(m)
                stack.append(m)
                total += m
    
    print("part2=", total)

part1()
part2()