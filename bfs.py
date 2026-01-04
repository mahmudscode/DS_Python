from collections import deque

def bfs(graph, start):
    """
    Perform BFS traversal starting from a given node.
    
    Args:
        graph: Dictionary representing adjacency list
        start: Starting node
    """
    visited = set()
    queue = deque([start])
    visited.add(start)
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return result

# Get input from user
n = int(input("Enter number of nodes: "))
graph = {i: [] for i in range(n)}

print("Enter edges (format: u v, or -1 to stop):")
while True:
    edge_input = input().strip()
    if edge_input == "-1":
        break
    u, v = map(int, edge_input.split())
    graph[u].append(v)
    graph[v].append(u)  # For undirected graph

start_node = int(input("Enter starting node: "))
result = bfs(graph, start_node)
print("BFS Traversal:", result)