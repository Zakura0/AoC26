from collections import defaultdict
import numpy as np


s = '''A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B'''

with open ("input.txt") as file:
     lines = [l for l in file.read().strip().splitlines()]
    
# lines = [l for l in s.strip().splitlines()]

def parse(line, axis):
    parts = line.split(' ')
    coef = defaultdict(int)
    loc = parts[0]
    if "is at" in line:
        # A = x
        coef[loc] += 1
        result_value = int(parts[3].split(',')[axis])
    elif "from" in line:
        # B = A + d  ->  B - A = d
        ref = parts[4]
        coef[loc] += 1
        coef[ref] -= 1
        result_value = int(parts[2].split(',')[axis])
    else:
        # D = (E + B) / 2
        # 2*D = E + B
        # 2·D − E − B = 0
        coef[loc] += 2
        coef[parts[3]] -= 1
        coef[parts[5]] -= 1
        result_value = 0
    removed_zeroes = dict()
    for node, factor in coef.items():
        if factor != 0:
            removed_zeroes[node] = factor
    return removed_zeroes, result_value

def solve(equations):
    nodes = set()
    for coef, result_value in equations:
        for node in coef:
            nodes.add(node)
    nodes = sorted(nodes)
    node_index = dict()
    for i, node in enumerate(nodes):
        node_index[node] = i

    matrix = np.zeros((len(equations), len(nodes)))
    result_values = np.zeros(len(equations))
    for row, (coef, result_value) in enumerate(equations):
        for node, factor in coef.items():
            matrix[row, node_index[node]] = factor
        result_values[row] = result_value

    results = np.linalg.lstsq(matrix, result_values)[0]

    solution = dict()
    for node in nodes:
        solution[node] = round(results[node_index[node]])
    return solution


equations_x = []
equations_y = []

for line in lines:
    equations_x.append(parse(line, 0))
    equations_y.append(parse(line, 1))

solution_x = solve(equations_x)
solution_y = solve(equations_y)

print(f"{solution_x['X']},{solution_y['X']}")
