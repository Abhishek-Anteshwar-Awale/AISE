"""
PRACTICAL 1
Write a Python program to demonstrate intelligent agents by
implementing a simple reflex agent (Vacuum Cleaner Agent).
"""

def vacuum_agent(location, status):
    if status == "Dirty":
        return "Suck"
    elif location == "A":
        return "Move Right"
    elif location == "B":
        return "Move Left"
    else:
        return "No Operation"

roomA = input("Enter status of Room A (Dirty/Clean): ")
roomB = input("Enter status of Room B (Dirty/Clean): ")

rooms = {
    "A": roomA,
    "B": roomB
}

current_location = input("Enter starting location (A/B): ").upper()

print("\nInitial Environment:")
print(rooms)

# Agent performs actions
for i in range(4):
    status = rooms[current_location]
    action = vacuum_agent(current_location, status)

    print(f"\nAgent is in Room {current_location}")
    print("Room Status:", status)
    print("Action:", action)

    if action == "Suck":
        rooms[current_location] = "Clean"
    elif action == "Move Right":
        current_location = "B"
    elif action == "Move Left":
        current_location = "A"
    else:
        break

print("\nFinal Environment:")
print(rooms)

"""
# Practical 1: Simple Reflex Vacuum Cleaner Agent

This program demonstrates an **intelligent agent**. The agent looks at its current room and follows a simple rule to decide what to do: clean the room if it is dirty; otherwise, move to the other room.

## Explanation, line by line

### The assignment

```python
PRACTICAL 1
Write a Python program to demonstrate intelligent agents by
implementing a simple reflex agent (Vacuum Cleaner Agent).
```

This is a **multi-line comment**, also called a docstring. It describes the practical. Python does not run these words as instructions.

### The agent’s decision rules

```python
def vacuum_agent(location, status):
```

Defines a function named `vacuum_agent`. It takes two inputs:

- `location`: the room the agent is currently in.
- `status`: whether that room is `"Dirty"` or `"Clean"`.

```python
    if status == "Dirty":
        return "Suck"
```

If the room is dirty, the agent returns the action `"Suck"` to clean it.

```python
    elif location == "A":
        return "Move Right"
```

If the room is clean and the agent is in Room A, it returns `"Move Right"`.

```python
    elif location == "B":
        return "Move Left"
```

If the room is clean and the agent is in Room B, it returns `"Move Left"`.

```python
    else:
        return "No Operation"
```

If none of the earlier conditions match, the function returns `"No Operation"`.

### Getting and storing the room conditions

```python
roomA = input("Enter status of Room A (Dirty/Clean): ")
roomB = input("Enter status of Room B (Dirty/Clean): ")
```

Asks the user to enter the condition of each room.

```python
rooms = {
    "A": roomA,
    "B": roomB
}
```

Stores the conditions in a dictionary. For example:

```python
{"A": "Dirty", "B": "Clean"}
```

### Choosing the starting room

```python
current_location = input("Enter starting location (A/B): ").upper()
```

Asks which room the agent starts in. `.upper()` converts the answer to uppercase, so `a` becomes `A`.

### Showing the initial environment

```python
print("\nInitial Environment:")
print(rooms)
```

Prints the conditions of both rooms before the agent acts. `\n` adds a blank line before the heading.

### Letting the agent act

```python
for i in range(4):
```

Starts a loop that allows the agent to perform up to four actions. The variable `i` tracks each repetition, though it is not used elsewhere in this program.

```python
    status = rooms[current_location]
```

Looks up the condition of the room where the agent is currently located.

```python
    action = vacuum_agent(current_location, status)
```

Calls the `vacuum_agent` function with the current room and its condition. The function returns the action to take.

### Displaying the agent’s decision

```python
    print(f"\nAgent is in Room {current_location}")
    print("Room Status:", status)
    print("Action:", action)
```

Prints the agent’s location, the room’s condition, and the action it chose. The `f` lets Python insert the current room into the first message.

### Carrying out the action

```python
    if action == "Suck":
        rooms[current_location] = "Clean"
```

If the action is `"Suck"`, changes the current room’s condition to `"Clean"`.

```python
    elif action == "Move Right":
        current_location = "B"
```

If the agent moves right, updates its location to Room B.

```python
    elif action == "Move Left":
        current_location = "A"
```

If the agent moves left, updates its location to Room A.

```python
    else:
        break
```

If the action is `"No Operation"` or another action that does not match the conditions, ends the loop.

### Showing the final environment

```python
print("\nFinal Environment:")
print(rooms)
```

Prints the condition of each room after the agent has finished acting.

## Sample input and how it works

```text
Enter status of Room A (Dirty/Clean): Dirty
Enter status of Room B (Dirty/Clean): Dirty
Enter starting location (A/B): A
```

The actions will be:

1. **Room A is dirty** → the agent chooses `"Suck"`. Room A becomes clean.
2. **Room A is clean** → the agent chooses `"Move Right"`. It moves to Room B.
3. **Room B is dirty** → the agent chooses `"Suck"`. Room B becomes clean.
4. **Room B is clean** → the agent chooses `"Move Left"`. It moves to Room A.

The loop then ends because it has performed four actions. The final environment is:

```text
{'A': 'Clean', 'B': 'Clean'}
```

## Conceptual explanation

A **simple reflex agent** chooses an action using the information it can observe right now. In this practical, it observes its current room and whether that room is dirty or clean. It does not plan ahead or remember earlier situations.

Its rules are:

| Current observation | Action |
|---|---|
| Current room is dirty | Suck |
| Current room is clean and agent is in A | Move Right |
| Current room is clean and agent is in B | Move Left |

The rooms and their conditions make up the **environment**. The room condition is the agent’s **percept** (what it observes), and cleaning or moving is an **action**.

**Practical note:** the loop always runs up to four times, even if both rooms become clean earlier. It also assumes the inputs are spelled exactly as `Dirty` or `Clean`.
"""