# Assignment 3
# Uniform Cost Search (UCS)

# Weighted graph
graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 5)],
    'C': [('B', 3)],
    'D': []
}


def ucs(graph, start, goal):

    # Each element contains: [cost, node, path]
    queue = [[0, start, [start]]]

    while queue:

        # Find the path with minimum cost
        min_index = 0

        for i in range(1, len(queue)):
            if queue[i][0] < queue[min_index][0]:
                min_index = i

        cost, node, path = queue.pop(min_index)

        # Check if goal is reached
        if node == goal:
            return path, cost

        # Add neighboring nodes
        for neighbor, edge_cost in graph[node]:
            new_cost = cost + edge_cost
            new_path = path + [neighbor]

            queue.append([new_cost, neighbor, new_path])

    return None, 0


# Starting and goal nodes
start = 'A'
goal = 'D'

path, cost = ucs(graph, start, goal)

print("Least-Cost Path:", " -> ".join(path))
print("Total Cost:", cost)

"""
# Assignment 3: Uniform Cost Search (UCS)

## 1. Assignment goal

The goal is to find the **least-cost path** from a starting node to a goal node in a weighted graph.

Think of the graph as a road map:

- **Nodes** are places.
- **Edges** are roads connecting places.
- **Edge costs** are the cost of travelling along each road. They might represent distance, time, or money.

The program starts at node `A` and tries to reach node `D`. It considers the cost of the whole route, not just the cost of the next road. If there is more than one way to reach the goal, UCS chooses the route with the lowest total cost.

The graph in this assignment is:

```text
A --2--> B --5--> D
 \       ^
  \--4-->C --3--/
```

More precisely, the code lists these directed connections:

- `A` to `B` costs `2`
- `A` to `C` costs `4`
- `B` to `D` costs `5`
- `C` to `B` costs `3`

The arrows matter: a connection from `A` to `B` does not automatically mean there is a connection from `B` to `A`.

## 2. Conceptual explanation

UCS keeps a list of possible paths it can explore. Each path has:

1. Its total cost so far
2. The node it currently reaches
3. The route taken to reach that node

At every step, UCS chooses the path with the **lowest total cost so far**. It then adds paths to that node’s neighbours and their costs.

For this graph:

- From `A`, UCS can reach `B` for cost `2` or `C` for cost `4`.
- It chooses `B` first because `2` is less than `4`.
- From `B`, it can reach `D` for an additional cost of `5`. That route costs `2 + 5 = 7`.
- UCS still has the option of visiting `C` for cost `4`, so it checks that route too.
- From `C`, it can reach `B` for an additional cost of `3`. That route to `B` costs `4 + 3 = 7`, and continuing to `D` would cost `7 + 5 = 12`.
- The least-cost route to `D` is therefore `A -> B -> D`, with total cost `7`.

Unlike BFS, UCS considers the cost of the edges. It does not simply choose the route with the fewest steps.

## 3. Line-by-line code explanation

### Defining the weighted graph

```python
# Assignment 3
# Uniform Cost Search (UCS)
```

These comments identify the assignment and algorithm. Python ignores lines that start with `#`.

```python
# Weighted graph
graph = {
```

Creates a dictionary called `graph`. The graph is **weighted** because each connection has a cost.

```python
    'A': [('B', 2), ('C', 4)],
```

From `A`, there are two possible connections:

- to `B`, costing `2`
- to `C`, costing `4`

Each pair contains a neighbour and the cost to reach it.

```python
    'B': [('D', 5)],
```

From `B`, there is a connection to `D` with a cost of `5`.

```python
    'C': [('B', 3)],
```

From `C`, there is a connection to `B` with a cost of `3`.

```python
    'D': []
}
```

There are no connections listed from `D`, so its list is empty. The closing brace finishes the dictionary.

### Defining the UCS function

```python
def ucs(graph, start, goal):
```

Defines a function called `ucs`. It receives:

- `graph`: the connections and their costs
- `start`: the node where the search begins
- `goal`: the node the search is trying to reach

```python
    # Each element contains: [cost, node, path]
    queue = [[0, start, [start]]]
```

Creates a list of paths to explore, called `queue`. At the beginning, there is one path:

- Cost so far: `0`
- Current node: the starting node
- Path: just the starting node

With start node `A`, it is:

```python
[[0, 'A', ['A']]]
```

```python
    while queue:
```

Repeats the search while there are still paths in the queue. When the queue becomes empty, there are no more paths to explore.

### Finding the cheapest path currently available

```python
        # Find the path with minimum cost
        min_index = 0
```

Assumes that the first item in the queue has the lowest cost. `min_index` stores the position of the cheapest item found so far.

```python
        for i in range(1, len(queue)):
```

Checks the remaining queue items, starting at position `1`.

```python
            if queue[i][0] < queue[min_index][0]:
```

Compares the cost of the current item with the lowest cost found so far. In each item, `[0]` means the cost.

```python
                min_index = i
```

If the current item is cheaper, saves its position as the new `min_index`.

```python
        cost, node, path = queue.pop(min_index)
```

Removes the cheapest item from the queue and stores its three parts in variables:

- `cost`: total cost so far
- `node`: current node
- `path`: route taken to reach it

### Checking whether the goal was reached

```python
        # Check if goal is reached
        if node == goal:
            return path, cost
```

If the current node is the goal, the function returns the path and its total cost. Because UCS selects the lowest-cost path first, the first goal path it returns has the least cost.

### Adding paths to neighbouring nodes

```python
        # Add neighboring nodes
        for neighbor, edge_cost in graph[node]:
```

Looks at every neighbour connected from the current node. For each connection, it gets the neighbour and the cost of that edge.

```python
            new_cost = cost + edge_cost
```

Calculates the total cost of reaching the neighbour by adding the new edge’s cost to the cost already spent.

```python
            new_path = path + [neighbor]
```

Creates a new path by adding the neighbour to the existing path. For example:

```python
['A'] + ['B']  # ['A', 'B']
```

```python
            queue.append([new_cost, neighbor, new_path])
```

Adds this new possible path to the queue so UCS can consider it later.

### Handling a search with no route to the goal

```python
    return None, 0
```

If the queue becomes empty without reaching the goal, the function returns `None` for the path and `0` for the cost.

### Choosing the start and goal

```python
# Starting and goal nodes
start = 'A'
goal = 'D'
```

Sets `A` as the starting node and `D` as the goal. These values are provided directly in the program, so it does not prompt the user for them.

### Running UCS and displaying the result

```python
path, cost = ucs(graph, start, goal)
```

Runs the search and stores the returned path and cost in `path` and `cost`.

```python
print("Least-Cost Path:", " -> ".join(path))
```

Prints the path. The `.join()` method puts `" -> "` between the node names.

```python
print("Total Cost:", cost)
```

Prints the total cost of the route.

## 4. Sample input and output

This program does **not** ask for input when it runs. The graph, starting node, and goal are written directly in the code:

```python
start = 'A'
goal = 'D'
```

For these values, the output is:

```text
Least-Cost Path: A -> B -> D
Total Cost: 7
```

The cost is `2 + 5 = 7`.

## Key ideas to remember

- A **weighted graph** has costs attached to its connections.
- UCS keeps track of the full cost of each possible route.
- It explores the route with the lowest total cost so far.
- The result includes both the least-cost path and its total cost.
"""