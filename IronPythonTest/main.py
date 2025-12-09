import clr
clr.AddReference("System")
from System.Collections.Generic import Queue

graph = {
    'A': ['B'],
    'B': ['C'],
    'C': ['B', 'D', 'F'],
    'D': ['C', 'E'],
    'E': ['F'],
    'F': []
}

currentLocation = 'A'
destination = 'E'


def Pathfind(start, end):
    queue = Queue[list]()
    queue.Enqueue([start])
    visited = set()

    while queue.Count > 0:
        path = queue.Dequeue()
        node = path[-1]

        if node == end:
            return path[1:]

        if node not in visited:
            visited.add(node)

            for neighbor in graph[node]:
                new_path = path + [neighbor]
                queue.Enqueue(new_path)

    return []


steps = Pathfind(currentLocation, destination)
print(steps)