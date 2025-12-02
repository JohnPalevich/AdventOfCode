

def part1(data):
    s = 50
    c = 0
    for line in data:
        l = line[0] == "L"
        count = int(line[1:])
        if l:
            s -= (count) + 100
            
        else:
            s += count
        s %= 100
        c += 1 if s==0 else 0
    return c

def part2(data):
    s = 50
    c = 0
    for line in data:
        sp = s
        line = line.rstrip("\n")
        l = line[0] == "L"
        count = int(line[1:])
        c += count // 100
        count %= 100
        if l:
            s -= (count)
        else:
            s += count
        
        if s == 0:
            c += 1
        elif s < 0:
            s += 100
            if sp != 0:
                c+=1
        elif s > 99:
            s -= 100
            c+= 1
    return c

if __name__ == "__main__":
    puzzle = "puzzle1"
    p1 = f"Input/{puzzle}_p1_input.txt"
    p2 = f"Input/{puzzle}_p2_input.txt"

    result1 = part1(open(p1).readlines())
    print(f"Part 1: {result1}")
    
    if open(p2, 'r').read().strip():
        result2 = part2(open(p2).readlines())
        print(f"Part 2: {result2}")