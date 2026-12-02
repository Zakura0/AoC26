with open ("input.txt") as file:
    instruction = file.read().strip()

pattern = 'roygbv'
pattern_len = len(pattern)

instruction_dict = {}
for waypoint in set(instruction):
    instruction_dict[waypoint] = instruction.count(waypoint)

result = 0
current = pattern.index('r')
for offset in range(pattern_len):
    target = (pattern.index('r') - offset) % pattern_len
    count = instruction_dict.get(pattern[target], 0)
    if not count:
        continue
    steps = (target - current) % pattern_len
    if not steps:
        result += 6
    else:
        result += steps
    result += (count - 1) * pattern_len
    current = target

print(result)
