from collections import deque

def water_jug():
    jug1, jug2 = 4, 3
    target = 2

    queue = deque([(0, 0)])
    visited = set()

    while queue:
        a, b = queue.popleft()

        if (a, b) in visited:
            continue

        visited.add((a, b))
        print(a, b)

        if a == target or b == target:
            print("Target reached!")
            return

        queue.append((jug1, b))
        queue.append((a, jug2))
        queue.append((0, b))
        queue.append((a, 0))
        queue.append((max(0, a-(jug2-b)), min(jug2, a+b)))
        queue.append((min(jug1, a+b), max(0, b-(jug1-a))))

water_jug()
