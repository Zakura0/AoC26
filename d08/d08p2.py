from math import isqrt


with open ("input.txt") as file:
    inpt = file.read()
    
s = '''Seed: abcde
Password start: 60
Password length: 8'''

parts = s.strip().splitlines()
#parts = inpt.strip().splitlines()
seed = parts[0].split(' ')[-1]
pw_start = int(parts[1].split(' ')[-1]) + 100000000000000
pw_length = int(parts[2].split(' ')[-1])

def get_char_for_index(seed, i):
    if i < len(seed):
        return seed[i]

    pos = i - len(seed)
    N = 1
    while pos >= N:
        pos -= N
        N += 1
    return get_char_for_index(seed, 2 * N - 2 - pos)

pw = ''
for i in range(pw_start - 1, pw_start - 1 + pw_length):
    pw += get_char_for_index(seed, i)
print(pw)