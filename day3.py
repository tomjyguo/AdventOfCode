def tree_count(grid):
    count = 0

    rows = len(grid)
    cols = len(grid[0])

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != '#':
                continue

            for d in range(1, min(rows - r, cols - c)):
                if (grid[r][c + d] == '#' and
                    grid[r + d][c] == '#' and
                    grid[r + d][c + d] == '#'):
                    count += 1
    return count

with open("./input/day3_input.txt", "r", encoding="utf-8") as file:
    grid = [line.strip() for line in file]

def tree_count_rotate(grid):
    trees = []

    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == '#':
                trees.append((r, c))

    diagonals = {}

    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            r1, c1 = trees[i]
            r2, c2 = trees[j]

            key = (r1 + r2, c1 + c2, (r1 - r2) ** 2 + (c1 - c2) ** 2)

            if key not in diagonals:
                diagonals[key] = []

            diagonals[key].append((i, j))

    count = 0

    for key in diagonals:
        pairs = diagonals[key]

        for i in range(len(pairs)):
            for j in range(i + 1, len(pairs)):
                a, b = pairs[i]
                c, d = pairs[j]

                if a != c and a != d and b != c and b != d:
                    r1, c1 = trees[a]
                    r2, c2 = trees[b]
                    r3, c3 = trees[c]
                    r4, c4 = trees[d]
                    dot = (r1 - r2) * (r3 - r4) + (c1 - c2) * (c3 - c4)
                    if dot == 0:
                        count += 1
                        
    return count

print(tree_count_rotate(grid))