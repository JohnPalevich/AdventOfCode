

def part1(data):
    tot = 0
    for line in data:
        parts = line.rstrip('\n').split(',')
        for part in parts:
            if part:
                rng = part.split('-')
                for i in range(int(rng[0]), int(rng[1])+1):
                    s = str(i)
                    if len(s) % 2 == 0:
                        if s[0:len(s)//2] == s[len(s)//2:]:
                            tot+=i

    return tot

def part2(data):
    tot = 0
    for line in data:
        parts = line.rstrip('\n').split(',')
        for part in parts:
            if part:
                rng = part.split('-')
                for i in range(int(rng[0]), int(rng[1])+1):
                    s = str(i)
                    for j in range(len(s)):
                        if len(s) == s.count(s[0:j]) * j:
                            tot += i
                            break
    return tot

if __name__ == "__main__":
    puzzle = "puzzle2"
    p1 = f"input/{puzzle}_p1_input.txt"
    p2 = f"input/{puzzle}_p2_input.txt"

    result1 = part1(open(p1).readlines())
    print(f"Part 1: {result1}")
    
    if open(p2, 'r').read().strip():
        result2 = part2(open(p2).readlines())
        print(f"Part 2: {result2}")