from collections import deque

def bfs(graph, root):
    visited = {root}
    queue = deque([root])
    
    while(queue):
        print(queue[0])
        for node in graph.get(queue[0], []):
            if node not in visited:
                visited.add(node)
                queue.append(node)
        queue.popleft()

    
graph1 = {'A': ['B', 'C'], 'B': ['C'], 'C': ['D'], 'D': ['B', 'C']}
graph2 = {'A': ['B', 'C'], 'B': ['A', 'D', 'E'], 'C': ['A'], 'D': ['B'], 'E': ['C', 'D']}

print("Graph 1 from root 'A'")
bfs(graph1, 'A')
print()

print("Graph 2 from root 'A'")
bfs(graph2, 'A')
print()

print("Graph 1 from root 'D'")
bfs(graph1, 'D')
print()

print("Graph 2 from root 'D'")
bfs(graph2, 'D')
