from math import sqrt
import numpy as np


with open ("input.txt") as file:
    input = file.read()
    
s = '''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3'''

lines = [l for l in input.strip().splitlines()]
    
connections = dict()
for line in lines:
    light, conns = line.split('-')
    conns = tuple(map(int, conns.split(',')))
    light = int(light)
    if light not in connections:
        connections[light] = conns
    else:
        connections[light] += conns
    for con in conns:
        if con not in connections:
            connections[con] = (light,)
        else:
            connections[con] += (light,)

n = len(connections)
side = int(sqrt(n))
grid = np.zeros((side, side), dtype=int)

corners = []
for node, neighbours in connections.items():
    if len(set(neighbours)) == 2:
        corners.append(node)
corner = corners[0]

seen = {corner}
grid[0, 0] = corner


for x in range(1, side):
    left = grid[0, x - 1]
    for nb in set(connections[left]):
        if nb not in seen and len(set(connections[nb])) <= 3:
            grid[0, x] = nb
            seen.add(nb)
            break
        
for y in range(1, side):
    for x in range(side):
        above = grid[y - 1, x]
        for nb in set(connections[above]):
            if nb not in seen:
                grid[y, x] = nb
                seen.add(nb)
                break

one_to_two = (29 - 47, 59 - 30)
one_to_three = (56 - 47, 35 - 30)

def pos(grid, id):
    for y in range(side):
        for x in range(side):
            if grid[y, x] == id:
                return y, x

steps = 0
while True:
    y1, x1 = pos(grid, 1)
    y2, x2 = pos(grid, 2)
    y3, x3 = pos(grid, 3)
    if (y2 - y1, x2 - x1) == one_to_two and (y3 - y1, x3 - x1) == one_to_three:
        break
    steps += 1
    if steps == 4:
        grid = np.transpose(grid)
    grid = np.rot90(grid)
    
before_y, before_x = pos(grid, 1)

diff_y, diff_x = 47 - before_y, 30 - before_x

y, x = pos(grid, 2026)
print(f"{x + diff_x},{y + diff_y}")


    

        