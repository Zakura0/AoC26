with open("input.txt", "r") as f:
    grid = f.read().strip().splitlines()
grid = [[c for c in l] for l in grid]

trees = set()
for r, row in enumerate(grid):
	for c, symbol in enumerate(row):
		if symbol == '#':
			trees.add((r, c))

squares = set()

def find_corresponding_squares(r, c, trees):
    H, W = len(grid), len(grid[0])
    for i in range(1, H):
        for j in range(0, W):
            local_group = [(r,c)]
            for dx, dy in [(i, j), (-j, i), (i - j, i + j)]:
                local_group.append((r+dx, c+dy))
                if (r+dx, c+dy) not in trees:
                    break
            else:
                squares.add(tuple(local_group))
            
                    
for tr, tc in trees:
    find_corresponding_squares(tr, tc, trees)

print(len(squares))