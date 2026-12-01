# Graph using adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

# Breadth-First Search (BFS)
def bfs(graph, start):
    queue = [start]
    visited = []

    while queue:
        node = queue.pop(0)

        if node not in visited:
            visited.append(node)
            queue = queue + graph[node]

    return visited


# Depth-First Search (DFS)
def dfs(graph, start, visited=None):
    if visited is None:
        visited = []

    if start not in visited:
        visited.append(start)

        for node in graph[start]:
            dfs(graph, node, visited)

    return visited


# Output
print("BFS Traversal:", bfs(graph, 'A'))
print("DFS Traversal:", dfs(graph, 'A'))



"""
# Assignment goal: Graph Traversal using BFS and DFS

The goal of this assignment is to create a **graph** and visit its nodes using two different methods: **Breadth-First Search (BFS)** and **Depth-First Search (DFS)**.

Imagine the graph as a map of places connected by roads. Each place is called a **node**, and each road is a **connection** or **edge**. The program starts at node `A`, follows the connections, and records the order in which it visits the nodes.

This graph uses arrows in one direction. For example, `A` connects to `B` and `C`, but the program does not assume that `B` connects back to `A`.

## The graph in this program

```text
        A
       / \
      B   C
     / \   \
    D   E   F
```

The program stores these connections:

- From `A`, go to `B` and `C`.
- From `B`, go to `D` and `E`.
- From `C`, go to `F`.
- `D`, `E`, and `F` have no further connections.

## What are BFS and DFS?

**BFS** visits nodes level by level. Starting at `A`, it visits `A`, then its nearby nodes `B` and `C`, then the next level `D`, `E`, and `F`. It uses a **queue**, which works like a line: the node that entered first is handled first.

**DFS** follows one path as far as it can before going back to try another path. Starting at `A`, this program goes to `B`, then `D`; when that path ends, it goes back and visits `E`, then returns to visit `C` and `F`. It uses **recursion**, where a function calls itself to continue exploring.

A **traversal** is simply the order in which the nodes are visited.

# Line-by-line code explanation

## 1. Creating the graph

```python
# Graph using adjacency list
```

This comment says that the graph is stored as an **adjacency list**. An adjacency list records each node and the nodes it connects to.

```python
graph = {
```

Creates a dictionary named `graph`. A dictionary stores information as key-value pairs.

```python
    'A': ['B', 'C'],
```

Node `A` is connected to `B` and `C`.

```python
    'B': ['D', 'E'],
```

Node `B` is connected to `D` and `E`.

```python
    'C': ['F'],
```

Node `C` is connected to `F`.

```python
    'D': [],
    'E': [],
    'F': []
```

Nodes `D`, `E`, and `F` have no connections leading from them, so each has an empty list.

```python
}
```

Ends the graph dictionary.

## 2. Breadth-First Search

```python
# Breadth-First Search (BFS)
```

This comment marks the BFS section.

```python
def bfs(graph, start):
```

Defines a function named `bfs`. It takes the graph and the starting node as inputs.

```python
    queue = [start]
```

Creates a queue containing the starting node. If the start is `A`, the queue is `['A']`.

```python
    visited = []
```

Creates an empty list to record nodes that have been visited.

```python
    while queue:
```

Repeats the indented steps while the queue still contains nodes. An empty list is treated as false, so the loop ends when the queue is empty.

```python
        node = queue.pop(0)
```

Removes and returns the first node in the queue. `pop(0)` removes the item at position zero.

```python
        if node not in visited:
```

Checks whether this node has already been visited. This prevents the program from visiting the same node again.

```python
            visited.append(node)
```

Adds the node to the visited list.

```python
            queue = queue + graph[node]
```

Adds this node’s connected neighbours to the end of the queue. For example, after visiting `A`, it adds `B` and `C`.

```python
    return visited
```

Returns the list of nodes in the order BFS visited them.

## 3. Depth-First Search

```python
# Depth-First Search (DFS)
```

This comment marks the DFS section.

```python
def dfs(graph, start, visited=None):
```

Defines a function named `dfs`. It takes the graph, the current starting node for this step, and an optional `visited` list.

```python
    if visited is None:
        visited = []
```

When DFS is first called, no visited list has been provided, so it creates an empty one.

Using `None` as the default lets all recursive calls share the same list as the search progresses.

```python
    if start not in visited:
```

Checks whether the current node has already been visited.

```python
        visited.append(start)
```

Adds the current node to the visited list.

```python
        for node in graph[start]:
```

Goes through each neighbour connected from the current node, one at a time.

```python
            dfs(graph, node, visited)
```

Calls `dfs` again for that neighbour. This is **recursion**: the function calls itself to explore deeper into the graph.

```python
    return visited
```

Once the search is finished, returns the list of nodes in the order DFS visited them.

## 4. Printing the results

```python
# Output
```

This comment marks the output section.

```python
print("BFS Traversal:", bfs(graph, 'A'))
```

Runs BFS starting at `A` and prints the result.

```python
print("DFS Traversal:", dfs(graph, 'A'))
```

Runs DFS starting at `A` and prints the result.

# Expected output

```text
BFS Traversal: ['A', 'B', 'C', 'D', 'E', 'F']
DFS Traversal: ['A', 'B', 'D', 'E', 'C', 'F']
```

The traversal order depends on the order of neighbours in the graph’s lists. Here, `B` appears before `C` in `A`’s list, so the searches explore `B` first.

# Key concepts for your practical exam

- **Graph:** A structure made of nodes and the connections between them.
- **Node:** An individual item in the graph, such as `A` or `B`.
- **Edge:** A connection from one node to another.
- **Adjacency list:** A way of storing each node and its connected neighbours.
- **Traversal:** Visiting nodes in a particular order.
- **Queue in BFS:** Processes the earliest-added node first, producing a level-by-level search.
- **Recursion in DFS:** The function calls itself to keep following a path before returning to earlier nodes.

A useful way to remember the difference: **BFS explores broadly by levels; DFS explores deeply along a path.**


"""