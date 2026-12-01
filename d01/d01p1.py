import math

with open ("input.txt") as file:
    ids = [int(id) for id in file.read().strip().splitlines()]
    
amounts = {}
for id in ids:
    amounts[id] = amounts.get(id, 0) + 1

amounts = dict(sorted(amounts.items(), key=lambda x: x[1], reverse=True))
top3 = list(amounts.keys())[:3]
    
print(math.prod(top3))