with open ("input.txt") as file:
    instruction = file.read().strip()
    
pattern = 'roygbv'
pattern_len = len(pattern)

steps = 0
current = pattern.index('r')
for i in instruction:
    target = pattern.index(i)
    result = (target - current) % pattern_len
    if not result:
        steps += 6
    else:
        steps += result
    current = target

print(steps)
    