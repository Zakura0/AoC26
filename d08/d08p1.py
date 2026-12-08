with open ("input.txt") as file:
    inpt = file.read()
    
s = '''Seed: abcde
Password start: 60
Password length: 8'''

# parts = s.strip().splitlines()
parts = inpt.strip().splitlines()
seed = parts[0].split(' ')[-1]
pw_start = int(parts[1].split(' ')[-1])
pw_length = int(parts[2].split(' ')[-1])

def extend_seed(seed, min_len):
    new_seed = seed
    N = 1
    while len(new_seed) < min_len:
        letters = new_seed[N - 1:N - 1 + N]
        rev = letters[::-1]
        new_seed = new_seed + rev
        N += 1
    return new_seed
        
res = extend_seed(seed, pw_start + pw_length)
print(res[pw_start - 1:pw_start + pw_length - 1])