with open("input.txt", "r") as f:
    grid = f.read().strip().splitlines()
grid = [[c for c in l] for l in grid]

# s = '''...#..
# ......
# F...F.
# L..7..
# ......
# ...#..'''

# grid = [[c for c in l] for l in s.splitlines()]

H, W = len(grid), len(grid[0])

def get_neighbours(r, c):
    neighbours = []
    for dr, dc in [(0, -1), (0, 1), (1, 0), (-1, 0)]:
        if r + dr < 0 or r + dr >= H or c + dc < 0 or c + dc >= W:
            neighbours.append((dr, dc, '#'))
        else:
            neighbours.append((dr, dc, grid[r + dr][c + dc]))
    return neighbours

component_prices = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

def get_price(r, c, component):
    comp_price = component_prices[component]
    factor = 1 + r + c * 1000
    return comp_price * factor

def get_possible_components(neighbours):
    up, down, left, right = False, False, False, False
    must_up, must_down, must_left, must_right = False, False, False, False
    for dr, dc, val in neighbours:
        if dr == 0 and dc == -1:
            if val == '.' or val == 'F' or val == 'L' or val == '-':
                left = True
            if val == 'F' or val == 'L' or val == '-':
                must_left = True
        if dr == 0 and dc == 1:
            if val == '.' or val == 'J' or val == '7' or val == '-':
                right = True
            if val == 'J' or val == '7' or val == '-':
                must_right = True
        if dr == 1 and dc == 0:
            if val == '.' or val == 'J' or val == 'L' or val == '|':
                down = True
            if val == 'J' or val == 'L' or val == '|':
                must_down = True
        if dr == -1 and dc == 0:
            if val == '.' or val == 'F' or val == '7' or val == '|':
                up = True
            if val == 'F' or val == '7' or val == '|':
                must_up = True
    possible = []
    if up and down and not must_left and not must_right:
        possible.append('|')
    if left and right and not must_up and not must_down:
        possible.append('-')
    if up and right and not must_down and not must_left:
        possible.append('L')
    if down and left and not must_up and not must_right:
        possible.append('7')
    if down and right and not must_up and not must_left:
        possible.append('F')
    if up and left and not must_down and not must_right:
        possible.append('J')
    return possible

final_price = 0
while True:
    added = 0
    for r, row in enumerate(grid):
        for c, col in enumerate(row):
            if grid[r][c] == '.':
                neighbours = get_neighbours(r, c)
                broken_neighbours = sum(val == '.' for _, _, val in neighbours)
                if broken_neighbours >= 3:
                    continue
                else:
                    comp = get_possible_components(neighbours)
                    if len(comp) == 1:
                        grid[r][c] = comp[0]
                        added += 1
    if added == 0:
        break

for r, row in enumerate(grid):
    for c, col in enumerate(row):
        if grid[r][c] == '#' or grid[r][c] == '.':
            continue
        final_price += get_price(r, c, grid[r][c])

# Use to generate grid for p2
# with open("gridp2.txt", "w") as f:
#     for row in grid:
#         f.write(''.join(row) + '\n')

# for row in grid:
#     print(''.join(row))

print(final_price)
    