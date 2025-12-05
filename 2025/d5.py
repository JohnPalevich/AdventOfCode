# Start Time: 11:50 pm
# End Time 12:02 am

from portion import closed

def part1(data):
    interval = None
    fresh_count = 0
    for line in data:
        line = line.rstrip('\n')
        if '-' in line:
            if interval is None:
                interval = closed(int(line.split('-')[0]), int(line.split('-')[1]))
            else:
                interval = interval | closed(int(line.split('-')[0]), int(line.split('-')[1]))
        elif line:
            if int(line) in interval:
                fresh_count+=1
    
    return fresh_count

def part2(data):
    interval = None
    for line in data:
        line = line.rstrip('\n')
        if '-' in line:
            if interval is None:
                interval = closed(int(line.split('-')[0]), int(line.split('-')[1]))
            else:
                interval = interval | closed(int(line.split('-')[0]), int(line.split('-')[1]))
    count = 0
    for inter in interval._intervals:
        count += (inter.upper - inter.lower + 1)
    return count

if __name__ == "__main__":
    puzzle = "puzzle5"
    p1 = f"input/{puzzle}_p1_input.txt"
    p2 = f"input/{puzzle}_p2_input.txt"

    result1 = part1(open(p1).readlines())
    print(f"Part 1: {result1}")
    
    if open(p2, 'r').read().strip():
        result2 = part2(open(p2).readlines())
        print(f"Part 2: {result2}")