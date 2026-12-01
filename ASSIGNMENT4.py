# Assignment 4
# Greedy Best-First Search and A* Search

# Weighted graph
graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 5)],
    'C': [('D', 3)],
    'D': []
}

# Heuristic values
heuristic = {
    'A': 7,
    'B': 5,
    'C': 3,
    'D': 0
}


# Greedy Best-First Search
def greedy_best_first(graph, heuristic, start, goal):

    queue = [[heuristic[start], start, [start]]]
    visited = []

    while queue:

        # Find node with smallest heuristic value
        min_index = 0

        for i in range(1, len(queue)):
            if queue[i][0] < queue[min_index][0]:
                min_index = i

        h, node, path = queue.pop(min_index)

        if node in visited:
            continue

        visited.append(node)

        # Goal reached
        if node == goal:
            return path

        # Add neighbors
        for neighbor, cost in graph[node]:
            if neighbor not in visited:
                queue.append(
                    [heuristic[neighbor], neighbor, path + [neighbor]]
                )

    return None


# A* Search
def a_star(graph, heuristic, start, goal):

    # [f_cost, g_cost, node, path]
    queue = [[heuristic[start], 0, start, [start]]]
    visited = []

    while queue:

        # Find node with smallest f cost
        min_index = 0

        for i in range(1, len(queue)):
            if queue[i][0] < queue[min_index][0]:
                min_index = i

        f, g, node, path = queue.pop(min_index)

        if node in visited:
            continue

        visited.append(node)

        # Goal reached
        if node == goal:
            return path, g

        # Add neighbors
        for neighbor, cost in graph[node]:

            if neighbor not in visited:

                new_g = g + cost
                new_f = new_g + heuristic[neighbor]

                queue.append(
                    [new_f, new_g, neighbor, path + [neighbor]]
                )

    return None, 0


# Starting and goal nodes
start = 'A'
goal = 'D'


# Greedy Best-First Search
greedy_path = greedy_best_first(
    graph, heuristic, start, goal
)

print("Greedy Best-First Search:")
print("Path:", " -> ".join(greedy_path))


# A* Search
a_star_path, cost = a_star(
    graph, heuristic, start, goal
)

print("\nA* Search:")
print("Path:", " -> ".join(a_star_path))
print("Total Cost:", cost)


"""
# Assignment 4: Greedy Best-First Search and A* Search

## 1. Assignment goal

This assignment compares two ways of searching a **weighted graph** for a path from a starting node to a goal.

The graph is like a road map:

- **Nodes** are places.
- **Edges** connect places.
- **Edge costs** represent the cost of travelling between places.
- **Heuristic values** are estimates of how far each node is from the goal.

The program starts at `A` and tries to reach `D`. It finds a path using two algorithms:

1. **Greedy Best-First Search** chooses which node to explore next using its heuristic estimate.
2. **A\* Search** considers both the cost already travelled and the estimated cost remaining.

The graph and heuristic values in this program are:

```text
A --2--> B --5--> D
 \                 ^
  \--4--> C --3----/

Heuristic estimates: A=7, B=5, C=3, D=0
```

The heuristic is a **guess** of the remaining cost to the goal. The goal has heuristic `0` because there is nothing left to travel once it is reached.

## 2. Conceptual explanation

### Greedy Best-First Search

Greedy search asks: **“Which available node looks closest to the goal?”**

It chooses the node with the smallest heuristic value. It does not include the cost already spent getting there. This can make it reach the goal quickly, but it does not always find the cheapest path.

For this graph:

- From `A`, it can choose `B` with heuristic `5` or `C` with heuristic `3`.
- It chooses `C` because `3` is smaller.
- From `C`, it can reach `D`, so the path is `A -> C -> D`.

### A* Search

A\* asks: **“Which route looks cheapest overall?”**

It calculates a score for each node:

```text
f = g + h
```

- `g` is the cost travelled so far.
- `h` is the estimated remaining cost to the goal.
- `f` is the combined score used to choose which route to explore next.

For this graph, A\* compares the routes through `B` and `C`, using both the costs of the edges and the heuristic estimates. It reaches `D` through `C` with a total cost of `4 + 3 = 7`.

Both algorithms return `A -> C -> D` for this particular graph. Greedy chooses it because `C` has the lower heuristic; A\* chooses it based on the combined travelled and estimated costs.

## 3. Line-by-line code explanation

### Creating the weighted graph

```python
# Assignment 4
# Greedy Best-First Search and A* Search
```

These comments identify the assignment and the algorithms.

```python
# Weighted graph
graph = {
```

Creates a dictionary to store the graph and the cost of each connection.

```python
    'A': [('B', 2), ('C', 4)],
```

From node `A`, the program can travel to `B` for cost `2` or to `C` for cost `4`.

```python
    'B': [('D', 5)],
```

From `B`, it can travel to `D` for cost `5`.

```python
    'C': [('D', 3)],
```

From `C`, it can travel to `D` for cost `3`.

```python
    'D': []
}
```

There are no outgoing connections from `D`. The closing brace finishes the graph dictionary.

### Storing heuristic values

```python
# Heuristic values
heuristic = {
```

Creates a dictionary to store the heuristic estimate for each node.

```python
    'A': 7,
    'B': 5,
    'C': 3,
    'D': 0
}
```

Stores the estimated remaining cost from each node to the goal. In this assignment, `D` is the goal, so its estimate is `0`.

## Greedy Best-First Search

```python
def greedy_best_first(graph, heuristic, start, goal):
```

Defines a function for Greedy Best-First Search. It receives the graph, heuristic values, starting node, and goal node.

```python
    queue = [[heuristic[start], start, [start]]]
```

Creates a list of nodes waiting to be explored. Each item contains:

1. The node’s heuristic value
2. The node
3. The path taken so far

Initially, the queue contains the starting node and the path consisting of just that node.

```python
    visited = []
```

Creates an empty list to track nodes that have already been explored.

```python
    while queue:
```

Repeats the search while there are still nodes in the queue.

```python
        # Find node with smallest heuristic value
        min_index = 0
```

Assumes the first queue item has the smallest heuristic value and stores its position.

```python
        for i in range(1, len(queue)):
```

Checks each remaining item in the queue.

```python
            if queue[i][0] < queue[min_index][0]:
                min_index = i
```

Compares heuristic values. In each queue item, `[0]` is the heuristic. If another item has a smaller value, its position becomes `min_index`.

```python
        h, node, path = queue.pop(min_index)
```

Removes the item with the smallest heuristic from the queue and stores its parts in `h`, `node`, and `path`.

```python
        if node in visited:
            continue
```

If the node has already been explored, skips it and goes back to the start of the loop.

```python
        visited.append(node)
```

Marks the current node as visited.

```python
        # Goal reached
        if node == goal:
            return path
```

If the current node is the goal, returns the path that reached it.

```python
        # Add neighbors
        for neighbor, cost in graph[node]:
```

Looks at each neighbour connected from the current node. Here, `cost` is read from the graph, but Greedy Best-First Search does not use it to select the next node.

```python
            if neighbor not in visited:
```

Checks that the neighbour has not already been visited.

```python
                queue.append(
                    [heuristic[neighbor], neighbor, path + [neighbor]]
                )
```

Adds the neighbour to the queue, along with its heuristic and the path extended to include that neighbour.

```python
    return None
```

If the queue becomes empty before the goal is found, returns `None`.

## A* Search

```python
def a_star(graph, heuristic, start, goal):
```

Defines the A\* search function. It receives the graph, heuristic values, starting node, and goal node.

```python
    # [f_cost, g_cost, node, path]
    queue = [[heuristic[start], 0, start, [start]]]
```

Creates the queue. Each item stores:

1. `f_cost`: the combined score `g + h`
2. `g_cost`: the cost travelled so far
3. The current node
4. The path taken

At the start, the cost travelled (`g`) is `0`, so the first combined score is the start node’s heuristic.

```python
    visited = []
```

Creates a list of nodes that have already been explored.

```python
    while queue:
```

Continues while there are nodes in the queue.

```python
        # Find node with smallest f cost
        min_index = 0
```

Assumes the first item has the smallest `f` score and stores its position.

```python
        for i in range(1, len(queue)):
```

Checks the other queue items.

```python
            if queue[i][0] < queue[min_index][0]:
                min_index = i
```

Compares the `f` scores. In each queue item, `[0]` is its `f_cost`. The item with the smallest score is selected.

```python
        f, g, node, path = queue.pop(min_index)
```

Removes the selected item from the queue and stores its values:

- `f`: combined score
- `g`: cost travelled so far
- `node`: current node
- `path`: route taken to reach it

```python
        if node in visited:
            continue
```

Skips the node if it has already been explored.

```python
        visited.append(node)
```

Marks the current node as visited.

```python
        # Goal reached
        if node == goal:
            return path, g
```

If the goal is reached, returns both the path and the cost travelled to reach it.

```python
        # Add neighbors
        for neighbor, cost in graph[node]:
```

Looks at each neighbour of the current node and the cost of travelling to it.

```python
            if neighbor not in visited:
```

Only processes neighbours that have not yet been visited.

```python
                new_g = g + cost
```

Calculates the cost travelled to reach the neighbour.

```python
                new_f = new_g + heuristic[neighbor]
```

Calculates the A\* score by adding the cost travelled (`new_g`) to the heuristic estimate from the neighbour.

```python
                queue.append(
                    [new_f, new_g, neighbor, path + [neighbor]]
                )
```

Adds the neighbour, its scores, and the updated path to the queue.

```python
    return None, 0
```

If the goal is not found, returns `None` for the path and `0` for the cost.

## Choosing the starting node and goal

```python
# Starting and goal nodes
start = 'A'
goal = 'D'
```

Sets `A` as the starting node and `D` as the goal. These are set directly in the code, so the program does not ask the user to type them.

## Running Greedy Best-First Search

```python
greedy_path = greedy_best_first(
    graph, heuristic, start, goal
)
```

Runs Greedy Best-First Search with the graph, heuristic values, start, and goal. Stores the returned path in `greedy_path`.

```python
print("Greedy Best-First Search:")
print("Path:", " -> ".join(greedy_path))
```

Prints a heading and displays the path with arrows between nodes.

## Running A* Search

```python
a_star_path, cost = a_star(
    graph, heuristic, start, goal
)
```

Runs A\* Search and stores the returned path and total cost.

```python
print("\nA* Search:")
print("Path:", " -> ".join(a_star_path))
print("Total Cost:", cost)
```

Prints the A\* heading, path, and total cost. The `\n` adds a blank line before the heading.

## 4. Sample input and output

This program does not ask for input while running. The graph, heuristic values, starting node, and goal are already written in the code:

```python
start = 'A'
goal = 'D'
```

For those values, the output is:

```text
Greedy Best-First Search:
Path: A -> C -> D

A* Search:
Path: A -> C -> D
Total Cost: 7
```

The A\* path costs `4 + 3 = 7`.

## Key points for your practical exam

- **Greedy Best-First Search** chooses the next node using only its heuristic value, `h`.
- **A\* Search** uses `f = g + h`, combining the cost travelled with the estimated cost remaining.
- Both algorithms use a queue of paths to explore and a `visited` list to avoid exploring a node repeatedly.
- In this example, both find the path `A -> C -> D`. Their decision rules are different, so on other graphs their choices can differ.
- A\*’s guarantee of finding an optimal path depends on conditions such as using a suitable heuristic. The code also marks each node visited once, which can prevent it from correcting a more expensive route if that node is reached another way.

"""