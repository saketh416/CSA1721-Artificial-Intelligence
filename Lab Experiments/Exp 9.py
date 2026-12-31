from itertools import permutations

graph = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

cities = [1, 2, 3]
min_cost = float('inf')

for p in permutations(cities):
    path = (0,) + p + (0,)
    cost = sum(graph[path[i]][path[i+1]] for i in range(4))

    if cost < min_cost:
        min_cost = cost
        best_path = path

print("Shortest Path:", best_path)
print("Minimum Cost:", min_cost)
