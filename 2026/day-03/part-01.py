with open("input.txt") as file:
    input = file.read().strip()

lines = input.split()
grid = []

for line in lines:
    grid.append(list(line))

squares = 0
for i in range(len(grid)):
    for j in range(len(grid[0])):
        cur = grid[i][j]
        if cur == "#":
            right_left = len(grid[0]) - (j + 1)
            down_left = len(grid) - (i + 1)
            least_itr = min(right_left, down_left)

            if least_itr == 0:
                continue

            for k in range(1, least_itr + 1):
                if grid[i][j + k] == "#" and grid[i + k][j] == "#":
                    if grid[i + k][j + k] == "#":
                        squares += 1
print(squares)
