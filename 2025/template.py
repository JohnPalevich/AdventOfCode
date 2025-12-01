

def part1(data):
    return

def part2(data):
    return

if __name__ == "__main__":
    puzzle = "puzzle1"
    p1 = f"input/{puzzle}_p1_input.txt"
    p2 = f"input/{puzzle}_p2_input.txt"

    result1 = part1(open(p1).read().strip())
    print(f"Part 1: {result1}")
    
    if open(p2, 'r').read().strip():
        result2 = part2(open(p2).read().strip())
        print(f"Part 2: {result2}")