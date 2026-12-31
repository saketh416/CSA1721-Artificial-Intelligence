graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 2), ('E', 4)],
    'C': [('F', 2)],
    'D': [],
    'E': [('F', 1)],
    'F': []
}

h = {'A': 5, 'B': 4, 'C': 2, 'D': 3, 'E': 1, 'F': 0}

open_list = [(0, 'A')]
cost = {'A': 0}

while open_list:
    open_list.sort()
    f, node = open_list.pop(0)

    if node == 'F':
        print("Goal Reached:", node)
        break

    for n, c in graph[node]:
        new_cost = cost[node] + c

        if n not in cost or new_cost < cost[n]:
            cost[n] = new_cost
            open_list.append((new_cost + h[n], n))
