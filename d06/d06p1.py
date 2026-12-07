from math import sqrt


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
max_steps = sqrt(n) - 1

for node in connections:
    seen = {node}
    steps = 0
    queue = [(node)]
    while steps <= max_steps:
        new_queue = []
        for light in queue:
            conns = connections[light]
            for con in conns:
                if con not in seen:
                    seen.add(con)
                    new_queue.append(con)
        queue = new_queue
        steps += 1
    if not queue:
        print(node)
        break
    else:
        continue
