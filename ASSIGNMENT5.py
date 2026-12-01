# Assignment 5
# Hill Climbing Algorithm for 8-Queens Problem


# Calculate number of conflicts
def calculate_conflicts(board):

    conflicts = 0
    n = len(board)

    for i in range(n):
        for j in range(i + 1, n):

            # Same column
            if board[i] == board[j]:
                conflicts += 1

            # Same diagonal
            elif abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts


# Generate a neighboring state
def get_best_neighbor(board):

    best_board = board[:]
    best_conflicts = calculate_conflicts(board)

    n = len(board)

    for row in range(n):

        current_column = board[row]

        for column in range(n):

            if column == current_column:
                continue

            # Create a new board
            new_board = board[:]
            new_board[row] = column

            # Calculate conflicts
            new_conflicts = calculate_conflicts(new_board)

            # Select better neighbor
            if new_conflicts < best_conflicts:
                best_conflicts = new_conflicts
                best_board = new_board

    return best_board, best_conflicts


# Hill Climbing algorithm
def hill_climbing():

    # Initial solution
    board = [0, 0, 0, 0, 0, 0, 0, 0]

    print("Initial Board:", board)
    print("Initial Conflicts:", calculate_conflicts(board))

    while True:

        current_conflicts = calculate_conflicts(board)

        # Solution found
        if current_conflicts == 0:
            return board

        # Find best neighboring state
        next_board, next_conflicts = get_best_neighbor(board)

        # No better solution available
        if next_conflicts >= current_conflicts:
            print("Hill Climbing stopped at local optimum.")
            return board

        # Move to better state
        board = next_board

        print("Board:", board)
        print("Conflicts:", next_conflicts)


# Run the algorithm
solution = hill_climbing()

print("\nFinal Solution:")
print(solution)

print("Final Conflicts:",
      calculate_conflicts(solution))


"""
# Assignment 5: Hill Climbing for the 8-Queens Problem

## 1. Assignment goal

The goal is to place **eight queens on a chessboard** so that no queen can attack another queen.

A queen can attack another queen if they are in the same:

- **Column**
- **Diagonal**

This program represents the board using a list of eight numbers. Each list position represents a row, and the number at that position represents the queen’s column.

For example:

```python
[0, 2, 4, 6, 1, 3, 5, 7]
```

means:

- The queen in row `0` is in column `0`.
- The queen in row `1` is in column `2`.
- The queen in row `2` is in column `4`.
- And so on.

Python counts from `0`, so the row and column numbers go from `0` to `7`.

The program uses **hill climbing** to improve a board step by step. It counts how many pairs of queens attack each other, then moves one queen to a different column if that reduces the number of conflicts. The aim is to reach **zero conflicts**.

## 2. Conceptual explanation

Think of every possible board arrangement as a state. The program gives each state a score: the number of pairs of queens that can attack each other. A lower score is better, and `0` means a solution.

Hill climbing works like this:

1. Start with an initial board.
2. Check the number of conflicts.
3. Try moving one queen to another column in its row.
4. Choose a move that reduces the number of conflicts.
5. Repeat until there are no conflicts or no move improves the board.

The initial board is:

```python
[0, 0, 0, 0, 0, 0, 0, 0]
```

This puts all eight queens in column `0`, so they conflict with one another. The algorithm tries to reduce those conflicts.

A **local optimum** is a board where none of the moves this program tries improves the score, even though the score is not zero. If that happens, the program stops. This implementation starts from one fixed board and does not restart or make sideways moves, so it may stop at a local optimum instead of finding a solution on a particular run.

## 3. Line-by-line code explanation

### Counting queen conflicts

```python
# Calculate number of conflicts
def calculate_conflicts(board):
```

Defines a function named `calculate_conflicts`. It receives a board and counts how many pairs of queens attack each other.

```python
    conflicts = 0
```

Starts the conflict count at zero.

```python
    n = len(board)
```

Gets the size of the board. For this program, `n` is `8`.

```python
    for i in range(n):
```

Goes through each queen, using `i` as the queen’s row number.

```python
        for j in range(i + 1, n):
```

For each queen, checks the queens that come after it. This counts each pair once instead of checking the same pair twice.

```python
            # Same column
            if board[i] == board[j]:
                conflicts += 1
```

If two queens have the same column number, they attack each other. The program adds one conflict.

```python
            # Same diagonal
            elif abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1
```

Checks whether two queens share a diagonal.

Two queens share a diagonal when the difference between their columns equals the difference between their rows. `abs()` means “absolute value,” so the differences are treated as positive numbers.

```python
    return conflicts
```

Returns the total number of attacking queen pairs.

Because this board has only one queen in each row, the program does not need to check for two queens in the same row.

### Finding a better neighbouring board

```python
# Generate a neighboring state
def get_best_neighbor(board):
```

Defines a function that looks for a board arrangement with fewer conflicts. A **neighbouring state** is made by moving one queen to a different column in its current row.

```python
    best_board = board[:]
```

Makes a copy of the current board and uses it as the best board found so far. `[:]` copies the list.

```python
    best_conflicts = calculate_conflicts(board)
```

Counts the conflicts in the current board.

```python
    n = len(board)
```

Stores the board size, which is `8`.

```python
    for row in range(n):
```

Tries moving the queen in every row.

```python
        current_column = board[row]
```

Stores the column where the queen in this row currently sits.

```python
        for column in range(n):
```

Tries every possible column, from `0` to `7`.

```python
            if column == current_column:
                continue
```

Skips the queen’s current column because leaving it there would not create a new board. `continue` moves to the next column to try.

```python
            # Create a new board
            new_board = board[:]
```

Creates a copy of the current board to test a possible move.

```python
            new_board[row] = column
```

Moves the queen in this row to the column currently being tested.

```python
            # Calculate conflicts
            new_conflicts = calculate_conflicts(new_board)
```

Counts the conflicts in this new board arrangement.

```python
            # Select better neighbor
            if new_conflicts < best_conflicts:
```

Checks whether this arrangement has fewer conflicts than the best one found so far.

```python
                best_conflicts = new_conflicts
                best_board = new_board
```

If it is better, saves its conflict count and board as the new best neighbour.

```python
    return best_board, best_conflicts
```

Returns the best board found and its number of conflicts. If no move improves the board, it returns a copy of the current board and its current conflict count.

### Running the hill-climbing algorithm

```python
# Hill Climbing algorithm
def hill_climbing():
```

Defines the main hill-climbing function. It does not need any input arguments because it creates its starting board inside the function.

```python
    # Initial solution
    board = [0, 0, 0, 0, 0, 0, 0, 0]
```

Creates the starting board. It has eight rows, and each queen begins in column `0`.

```python
    print("Initial Board:", board)
    print("Initial Conflicts:", calculate_conflicts(board))
```

Displays the initial board and counts its conflicts.

```python
    while True:
```

Starts a loop that continues until the function reaches a `return` statement.

```python
        current_conflicts = calculate_conflicts(board)
```

Counts the conflicts in the current board.

```python
        # Solution found
        if current_conflicts == 0:
            return board
```

If there are no conflicts, returns the board because a solution has been found.

```python
        # Find best neighboring state
        next_board, next_conflicts = get_best_neighbor(board)
```

Looks for the best board reachable by moving one queen, and stores that board and its conflict count.

```python
        # No better solution available
        if next_conflicts >= current_conflicts:
```

Checks whether the best neighbour has the same number of conflicts or more. If so, the algorithm cannot find an improving move.

```python
            print("Hill Climbing stopped at local optimum.")
            return board
```

Displays a message and returns the current board. It may be a local optimum rather than a complete solution.

```python
        # Move to better state
        board = next_board
```

Updates the current board to the better board found.

```python
        print("Board:", board)
        print("Conflicts:", next_conflicts)
```

Displays the improved board and its conflict count.

### Running the program and showing the final result

```python
# Run the algorithm
solution = hill_climbing()
```

Runs the hill-climbing function and saves the returned board in `solution`.

```python
print("\nFinal Solution:")
print(solution)
```

Prints a heading and the final board. `\n` adds a blank line before the heading.

```python
print("Final Conflicts:",
      calculate_conflicts(solution))
```

Counts and prints the number of conflicts in the final board. A valid solution has `0` final conflicts.

## 4. Sample output

This program does not ask for input. It starts with the board defined inside the code. The exact boards it prints depend on which improving move it finds first. The output follows this general pattern:

```text
Initial Board: [0, 0, 0, 0, 0, 0, 0, 0]
Initial Conflicts: 28
Board: [...]
Conflicts: ...
...
Final Solution:
[...]
Final Conflicts: 0
```

If the search gets stuck, it may instead print:

```text
Hill Climbing stopped at local optimum.
```

In that case, the final conflict count will be greater than `0`, so the returned board is not a complete solution.

## Key ideas for your practical exam

- A **state** is one arrangement of queens on the board.
- A **conflict** is a pair of queens that can attack each other.
- A **neighbouring state** is made by moving one queen to a different column in its row.
- **Hill climbing** repeatedly chooses a neighbour with fewer conflicts.
- A **solution** has zero conflicts.
- A **local optimum** is a state where the algorithm cannot find a better neighbour, even though conflicts remain.
"""