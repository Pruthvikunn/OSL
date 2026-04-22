# Breadth First Search (BFS)
# Graph using dictionary
graph = {
'A': ['B', 'C'],
'B': ['D', 'E'],
'C': ['F'],
'D': [],
'E': [],
'F': []
}
# Queue for BFS
queue = []
visited = []
# Start node
start = 'A'
# Add start node
queue.append(start)
visited.append(start)
while queue:
    node = queue.pop(0) # remove first element
print(node, end=" ")
for neighbor in graph[node]:
  if neighbor not in visited:
   queue.append(neighbor)
visited.append(neighbor)