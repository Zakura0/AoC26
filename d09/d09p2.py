with open("gridp2.txt", "r") as f:
    grid = f.read().strip().splitlines()
grid = [[c for c in l] for l in grid]

s='''F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ'''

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