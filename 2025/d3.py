import functools

def part1(data):
    tot = 0
    for line in data:
        line = line.rstrip('\n')
        a=0
        best = 0
        for i in range(len(line)):
            b=0
            for j in range(i+1, len(line)):
                if int(line[i]) > a:
                    a = int(line[i])
                if int(line[j]) > b:
                    b = int(line[j])

            v = a*10 +b
            if v > best:
                best = v
        tot += best
    return tot

# Solution is too slow for actual input
def recursive_search(line, index, current_sum):
    if index == 12 or line == "":
        return current_sum
    keep = recursive_search(line[1:], index+1, current_sum*10 + int(line[0]))
    skip = recursive_search(line[1:], index, current_sum)
    return max(keep, skip)

def part2(data):
    tot = 0
    digits = 12
    for line in data:
        line = line.rstrip('\n')
        dp = [0] * digits
        for i in range(len(line)):
            for j in range(digits):
                # if new number is larger than previous number at our index and we will hit expected digits
                if int(line[i]) > dp[j] and len(line) - i >= digits - j:
                    dp[j] = int(line[i])
                    # reset trailing values to 0
                    dp[j+1:] = [0] * (digits - 1 - j)
                    break
        v = functools.reduce(lambda acc, x: acc * 10 + x, dp, 0)
        tot += v
    return tot

if __name__ == "__main__":
    puzzle = "puzzle3"
    p1 = f"input/{puzzle}_p1_input.txt"
    p2 = f"input/{puzzle}_p2_input.txt"

    result1 = part1(open(p1).readlines())
    print(f"Part 1: {result1}")
    
    if open(p2, 'r').read().strip():
        result2 = part2(open(p2).readlines())
        print(f"Part 2: {result2}")