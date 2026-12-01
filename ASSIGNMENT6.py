import networkx as nx
import matplotlib.pyplot as plt

# Graph with 9 vertices
graph = {
    0: [1, 2, 3],
    1: [0, 2, 4],
    2: [0, 1, 5],
    3: [0, 4, 6],
    4: [1, 3, 5, 7],
    5: [2, 4, 8],
    6: [3, 7],
    7: [4, 6, 8],
    8: [5, 7]
}

# Available colors
color_names = ["Orange", "Purple", "Cyan", "Pink"]


# Check whether a color is safe
def is_safe(vertex, color, colors):
    for neighbor in graph[vertex]:
        if colors[neighbor] == color:
            return False
    return True


# Backtracking function
def color_graph(vertex, number_of_colors, colors):

    # All vertices are colored
    if vertex == len(graph):
        return True

    # Try each available color
    for color in range(number_of_colors):

        if is_safe(vertex, color, colors):

            colors[vertex] = color

            # Try coloring the next vertex
            if color_graph(vertex + 1, number_of_colors, colors):
                return True

            # Backtrack
            colors[vertex] = -1

    return False


# Find minimum number of colors
def find_minimum_colors():

    for number_of_colors in range(1, len(graph) + 1):

        colors = [-1] * len(graph)

        if color_graph(0, number_of_colors, colors):
            return number_of_colors, colors

    return None, None


# Find minimum coloring
minimum_colors, colors = find_minimum_colors()


# Display result
print("Graph Coloring using CSP and Backtracking")
print("------------------------------------------")

print("\nGraph Structure:")

for vertex in graph:
    print(vertex, "->", graph[vertex])

print("\nMinimum number of colors required:", minimum_colors)

print("\nColor assigned to each vertex:")

for vertex in graph:
    print(
        "Vertex",
        vertex,
        "->",
        color_names[colors[vertex]]
    )


# Create graph for visualization
G = nx.Graph()

# Add vertices
G.add_nodes_from(graph.keys())

# Add edges
for vertex in graph:
    for neighbor in graph[vertex]:
        G.add_edge(vertex, neighbor)


# Convert color numbers into color names
node_colors = [
    color_names[colors[i]].lower()
    for i in G.nodes()
]


# Draw graph
pos = nx.spring_layout(G, seed=25)

nx.draw(
    G,
    pos,
    with_labels=True,
    node_color=node_colors,
    node_size=1100,
    font_size=12,
    font_weight="bold"
)

plt.title(
    "CSP Graph Coloring using Backtracking - "
    + str(minimum_colors)
    + " Colors"
)

plt.show()


"""
# Graph Coloring using CSP and Backtracking

## 1. Assignment goal

This program colors the vertices of a graph so that **no two connected vertices have the same color**. It also searches for the **minimum number of colors** needed.

A graph is made up of:

- **Vertices** (also called nodes): the numbered points, from `0` to `8`.
- **Edges**: connections between vertices.

For example, vertex `0` is connected to vertices `1`, `2`, and `3`. So vertex `0` must have a different color from each of those neighbors.

The program treats graph coloring as a **Constraint Satisfaction Problem (CSP)**:

- **Variables:** the vertices that need colors.
- **Domains:** the available colors.
- **Constraints:** connected vertices must have different colors.

It uses **backtracking** to try colors. If a choice causes a conflict later, it goes back and tries another color.

The program also uses `networkx` and `matplotlib` to draw the colored graph.

## 2. Conceptual explanation

The coloring process works like this:

1. Start with vertex `0`.
2. Try a color and check whether any already-colored neighbor has that color.
3. If it is safe, keep the color and move to the next vertex.
4. If no color works, go back to the previous vertex, change its color, and try again. This is called **backtracking**.
5. Repeat until every vertex has a valid color.
6. Try using one color, then two, then three, and so on. The first number that works is the minimum number found.

The **minimum** depends on the graph’s connections. Even if four colors are listed, the search may find that fewer are enough.

## 3. Line-by-line code explanation

### Importing libraries

```python
import networkx as nx
```

Imports the `networkx` library, which helps create and draw graphs. The name `nx` is a shorter alias.

```python
import matplotlib.pyplot as plt
```

Imports the plotting tools used to display the graph. The alias `plt` is commonly used for `matplotlib.pyplot`.

### Defining the graph

```python
# Graph with 9 vertices
graph = {
```

Begins a dictionary that stores the graph’s connections. The keys are vertices, and each value is a list of that vertex’s neighbors.

```python
    0: [1, 2, 3],
    1: [0, 2, 4],
    2: [0, 1, 5],
```

For example, vertex `0` is connected to `1`, `2`, and `3`. Vertex `1` is connected to `0`, `2`, and `4`.

```python
    3: [0, 4, 6],
    4: [1, 3, 5, 7],
    5: [2, 4, 8],
    6: [3, 7],
    7: [4, 6, 8],
    8: [5, 7]
}
```

Lists the remaining connections and closes the dictionary. Because the graph is undirected, connections are listed in both vertices’ neighbor lists. For example, `0` lists `1`, and `1` also lists `0`.

### Listing available colors

```python
# Available colors
color_names = ["Orange", "Purple", "Cyan", "Pink"]
```

Creates a list of the colors the program can use. Internally, the program represents them by numbers:

- `0` means Orange
- `1` means Purple
- `2` means Cyan
- `3` means Pink

### Checking whether a color is safe

```python
# Check whether a color is safe
def is_safe(vertex, color, colors):
```

Defines a function to check whether assigning a particular color to a vertex would cause a conflict.

```python
    for neighbor in graph[vertex]:
```

Looks at every neighbor of the vertex being considered.

```python
        if colors[neighbor] == color:
            return False
```

If a neighbor already has the color being considered, the color is not safe. The function returns `False`.

```python
    return True
```

If none of the neighbors has that color, it is safe, so the function returns `True`.

Uncolored vertices have the value `-1`. Since `-1` is not one of the color numbers, they do not match a color being tested.

### Coloring the graph with backtracking

```python
# Backtracking function
def color_graph(vertex, number_of_colors, colors):
```

Defines the recursive function that tries to color the graph. It receives:

- `vertex`: the vertex it is currently trying to color.
- `number_of_colors`: how many colors it is allowed to use.
- `colors`: the list of assigned color numbers.

```python
    # All vertices are colored
    if vertex == len(graph):
        return True
```

If `vertex` equals the number of vertices, all vertices have been colored successfully. The function returns `True`.

```python
    # Try each available color
    for color in range(number_of_colors):
```

Tries each allowed color number, starting at `0`.

```python
        if is_safe(vertex, color, colors):
```

Checks whether the color can be assigned without matching a colored neighbor.

```python
            colors[vertex] = color
```

Assigns the color to the current vertex.

```python
            # Try coloring the next vertex
            if color_graph(vertex + 1, number_of_colors, colors):
                return True
```

Recursively tries to color the next vertex. If the rest of the graph can be colored successfully, returns `True`.

```python
            # Backtrack
            colors[vertex] = -1
```

If coloring the next vertices fails, removes this color assignment by resetting it to `-1`. The loop can then try a different color for the current vertex. This step is called **backtracking**.

```python
    return False
```

If none of the available colors works for this vertex, returns `False` to signal that this attempt cannot produce a valid coloring.

### Finding the minimum number of colors

```python
# Find minimum number of colors
def find_minimum_colors():
```

Defines a function that tries increasing numbers of colors until it finds a valid coloring.

```python
    for number_of_colors in range(1, len(graph) + 1):
```

Tries using `1`, then `2`, then `3` colors, and so on. It tests up to the number of vertices.

```python
        colors = [-1] * len(graph)
```

Creates a list with one entry per vertex, setting every entry to `-1` to mean “not colored yet.”

```python
        if color_graph(0, number_of_colors, colors):
            return number_of_colors, colors
```

Starts coloring from vertex `0`. If all vertices can be colored successfully, returns the number of colors used and the completed color list.

```python
    return None, None
```

If no coloring is found, returns `None` for both results. For this graph, a coloring is expected to be found.

### Finding the coloring

```python
# Find minimum coloring
minimum_colors, colors = find_minimum_colors()
```

Runs the minimum-color search and stores the results:

- `minimum_colors`: the number of colors found.
- `colors`: each vertex’s assigned color number.

### Printing the graph and result

```python
# Display result
print("Graph Coloring using CSP and Backtracking")
print("------------------------------------------")
```

Prints a heading for the results.

```python
print("\nGraph Structure:")
```

Prints a graph heading. `\n` adds a blank line first.

```python
for vertex in graph:
    print(vertex, "->", graph[vertex])
```

Prints each vertex and the list of its neighbors.

```python
print("\nMinimum number of colors required:", minimum_colors)
```

Prints the minimum number of colors found by the search.

```python
print("\nColor assigned to each vertex:")
```

Prints a heading for the color assignments.

```python
for vertex in graph:
```

Goes through each vertex in the graph.

```python
    print(
        "Vertex",
        vertex,
        "->",
        color_names[colors[vertex]]
    )
```

Prints each vertex’s color. `colors[vertex]` gives its color number, and `color_names[...]` converts that number to a color name.

### Creating a graph for drawing

```python
# Create graph for visualization
G = nx.Graph()
```

Creates an undirected graph using NetworkX. The name `G` is used for the graph that will be drawn.

```python
# Add vertices
G.add_nodes_from(graph.keys())
```

Adds all the vertices from the dictionary to the NetworkX graph.

```python
# Add edges
for vertex in graph:
    for neighbor in graph[vertex]:
        G.add_edge(vertex, neighbor)
```

Goes through every vertex and neighbor and adds a connecting edge to the NetworkX graph. Since it is an undirected graph, each connection represents a link both ways.

### Matching colors to the vertices

```python
# Convert color numbers into color names
node_colors = [
    color_names[colors[i]].lower()
    for i in G.nodes()
]
```

Builds a list of drawing colors in the same order as the graph’s nodes. It converts names such as `"Orange"` to lowercase, which Matplotlib can use as color names.

### Drawing the graph

```python
# Draw graph
pos = nx.spring_layout(G, seed=25)
```

Calculates positions for the vertices so the graph can be drawn. The `seed=25` makes the layout repeatable, so it tends to place the nodes in the same positions each time.

```python
nx.draw(
    G,
    pos,
    with_labels=True,
    node_color=node_colors,
    node_size=1100,
    font_size=12,
    font_weight="bold"
)
```

Draws the graph with:

- `G`: the graph to draw.
- `pos`: the node positions.
- `with_labels=True`: show each vertex number.
- `node_color=node_colors`: use the assigned colors.
- `node_size=1100`: set the size of each vertex.
- `font_size=12`: set the label size.
- `font_weight="bold"`: make labels bold.

```python
plt.title(
    "CSP Graph Coloring using Backtracking - "
    + str(minimum_colors)
    + " Colors"
)
```

Adds a title to the graph. `str(minimum_colors)` converts the number to text so it can be joined to the other strings.

```python
plt.show()
```

Displays the graph window.

## 4. Sample input and output

This program does **not** ask you to enter input. The graph and available colors are already written in the code.

When run, it prints the graph structure, the minimum number of colors it found, and the color assigned to each vertex. It then displays a graph with colored vertices.

The exact color names assigned can depend on the order in which the program tries colors. What matters is that **connected vertices have different colors**.

## Key concepts for your practical exam

- **Graph coloring:** Assigning colors to vertices so that connected vertices differ.
- **CSP:** A problem with variables, possible values, and rules that must be satisfied. Here, vertices are variables, colors are possible values, and neighbor color restrictions are constraints.
- **Backtracking:** Trying a choice, continuing, and undoing it if it prevents a solution.
- **Minimum coloring:** Trying an increasing number of colors and stopping at the first number that allows a valid coloring.
- **Visualization:** NetworkX builds the graph, and Matplotlib displays it.

**Code detail:** Although four colors are listed, the search tries a smaller number first and only uses as many color names as it finds necessary. The color labels are printed and used in the drawing based on the resulting color assignment.
"""