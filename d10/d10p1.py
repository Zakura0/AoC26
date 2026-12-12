with open("input.txt", "r") as f:
    regions = f.read().strip().split("\n\n")
    
def bfs(grid, start):
    visited = {start}
    queue = [start]
    steps = 0

    while queue:
        new_queue = []

        for r, c in queue:
            if grid[r][c] == 'S':
                return steps

            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if ((grid[nr][nc] == '.' or grid[nr][nc] == 'S') and (nr, nc) not in visited):
                    visited.add((nr, nc))
                    new_queue.append((nr, nc))

        queue = new_queue
        steps += 1
    
def solve_grid(grid):
    fewest_steps = 0
    for r, row in enumerate(grid):
        for c, col in enumerate(row):
            if grid[r][c] == '@':
                fewest_steps += bfs(grid, (r, c))
    return fewest_steps
                

result = 1    
    
for region in regions:
    grid = region.strip().splitlines()
    grid = [[c for c in l] for l in grid]
    result *= solve_grid(grid)
    
print(result)