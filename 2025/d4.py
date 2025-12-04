

def get_removable_rolls(grid):
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
    rolls = set()
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            dirC = 0
            if grid[i][j] == '@':
                for d in dirs:
                    ni, nj = i + d[0], j + d[1]
                    if 0 <= ni < len(grid) and 0 <= nj < len(grid[0]) and grid[ni][nj] == '@':
                        dirC += 1
                if dirC < 4 :
                    rolls.add((i, j))
    return rolls

def part1(data):
    grid = [list(line.rstrip("\n")) for line in data]
    removable_rolls = get_removable_rolls(grid)
    return len(removable_rolls)

def part2(data):
    grid = [list(line.rstrip("\n")) for line in data]
    removable_rolls = get_removable_rolls(grid)
    c = 0
    while removable_rolls:
        c += len(removable_rolls)
        for roll in removable_rolls:
            grid[roll[0]][roll[1]] = '.'
        removable_rolls = get_removable_rolls(grid)
    return c

if __name__ == "__main__":
    puzzle = "puzzle4"
    p1 = f"input/{puzzle}_p1_input.txt"
    p2 = f"input/{puzzle}_p2_input.txt"

    result1 = part1(open(p1).readlines())
    print(f"Part 1: {result1}")
    
    if open(p2, 'r').read().strip():
        result2 = part2(open(p2).readlines())
        print(f"Part 2: {result2}")