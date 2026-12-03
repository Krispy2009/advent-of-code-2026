trees = set()

with open('input.txt', 'r') as file:
    content = file.read()
    for idx, line in enumerate(content.splitlines()):
        for jdx, char in enumerate(line):
            if char == '#':
                trees.add((idx, jdx))
    MAX_X = len(line)
    MAX_Y = idx + 1


def check_squares(tree):
    count = 0
    x, y = tree
    squares = []
    for size in range(1, min(MAX_X - x, MAX_Y - y)):
        corners = [(x, y), (x + size, y), (x, y + size), (x + size, y + size)]
        if all(corner in trees for corner in corners):
            squares.append((size, corners))
            # print("FOUND SQUARE: ", size, corners)
            count += 1
    
    
    return count

total_squares = 0
for tree in trees:
    # print(f"Checking tree at {tree}")
    total_squares += check_squares(tree)


print(f"Total squares found: {total_squares}")
