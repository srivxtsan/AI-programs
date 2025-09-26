def water_jug(m, n, d):
    visited = set()
    queue = [(0, 0)]
    while queue:
        x, y = queue.pop(0)
        if (x, y) in visited:
            continue
        visited.add((x, y))
        if x == d or y == d:
            return True
        queue.append((m, y))
        queue.append((x, n))
        queue.append((0, y))
        queue.append((x, 0))
        pour = min(x, n - y)
        queue.append((x - pour, y + pour))
        pour = min(y, m - x)
        queue.append((x + pour, y - pour))
    return False

m, n, d = 4, 3, 2
if water_jug(m, n, d):
    print("Possible")
else:
    print("Not Possible")
