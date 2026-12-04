from itertools import product

with open ("input.txt") as file:
    sequences = [l for l in file.read().strip().splitlines()]

# sequences = '''o??v???y
# rgbrgbrgbr
# ?rv
# ??bg?v??
# ??b?????
# ???'''.strip().splitlines()

def find_shortest_sequence(s):
    for length in range(1, len(s) + 1):
        slice = s[:length]
        repeated = (slice * len(s))[:len(s)]
        if s == repeated:
            return slice
    

def find_instruction(s):
    if '?' not in s:
        return find_shortest_sequence(s)
    else:
        colors = set(s)
        colors.remove("?")
        if not colors:
            return 'r'
        wildcard_count = s.count("?")
        shortest = s
        for permutation in product(colors, repeat=wildcard_count):
            candidate = ''
            next = 0
            for c in s:
                if c == '?':
                    candidate += permutation[next]
                    next += 1
                else:
                    candidate += c
            seq = find_shortest_sequence(candidate)
            if len(seq) < len(shortest):
                shortest = seq
        return shortest
        
        
result = 0
for s in sequences:
    instruction = find_instruction(s)
    result += len(instruction)

print(result)