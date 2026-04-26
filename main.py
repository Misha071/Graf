def find_cycles(graph, start, K):
    cycles = set()

    def normalize(cycle):
        cycle = cycle[:-1]
        rotations = []

        for i in range(len(cycle)):
            rotated = cycle[i:] + cycle[:i]
            rotations.append(tuple(rotated))

        return min(rotations)

    def dfs(current, path, visited):
        for neighbor in graph.get(current, []):
            if neighbor == start and len(path) > 1:
                if len(path) + 1 <= K:
                    cycle = path + [start]
                    cycles.add(normalize(cycle))

            elif neighbor not in visited:
                if len(path) + 1 < K:
                    dfs(neighbor, path + [neighbor], visited | {neighbor})

    dfs(start, [start], {start})
    return cycles


graph = {
    0: [0, 1],
    1: [1, 2],
    2: [2, 0],
    3: [1, 3],
}

v = 0
K = 4

cycles = find_cycles(graph, v, K)

print("Циклы:")
for cycle in cycles:
    cycle = list(cycle)
    print(cycle + [cycle[0]])

print("Количество:", len(cycles))
print("Есть ли цикл:", len(cycles) > 0)