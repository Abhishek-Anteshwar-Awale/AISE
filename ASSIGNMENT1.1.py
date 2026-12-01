#ASSIGNMENT 1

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

history = {}

print("\nInitial Environment:")
print(rooms)

for i in range(10):

    if rooms["A"] == "Clean" and rooms["B"] == "Clean":
        print("\nBoth rooms are clean.")
        break

    status = rooms[current_location]
    state = (current_location, status)

    # Check if this situation has occurred before
    if state in history:
        action = history[state]
        print("\nUsing previous experience...")
    else:
        action = vacuum_agent(current_location, status)
        history[state] = action

    print(f"\nAgent is in Room {current_location}")
    print("Room Status:", status)
    print("Action:", action)

    # Perform action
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

print("\nStored History:")
for state, action in history.items():
    print(state, "->", action)




# # Assignment 1: Vacuum Cleaner Agent

# This program models a simple vacuum-cleaning agent that moves between two rooms, **A** and **B**. It checks whether its current room is dirty or clean, then chooses an action.

# ## What each part does

# ### 1. Choosing an action

# ```python
# def vacuum_agent(location, status):
# ```

# Defines a function called `vacuum_agent`. It receives the agent’s current room (`location`) and that room’s condition (`status`).

# ```python
#     if status == "Dirty":
#         return "Suck"
# ```

# If the current room is dirty, the agent chooses to clean it.

# ```python
#     elif location == "A":
#         return "Move Right"
# ```

# If the room is clean and the agent is in Room A, it chooses to move right toward Room B.

# ```python
#     elif location == "B":
#         return "Move Left"
# ```

# If the room is clean and the agent is in Room B, it chooses to move left toward Room A.

# ```python
#     else:
#         return "No Operation"
# ```

# If none of the earlier conditions match, the function returns `"No Operation"`.

# ### 2. Getting the room conditions

# ```python
# roomA = input("Enter status of Room A (Dirty/Clean): ")
# roomB = input("Enter status of Room B (Dirty/Clean): ")
# ```

# Asks the user to enter whether each room is `"Dirty"` or `"Clean"`.

# ### 3. Storing the room conditions

# ```python
# rooms = {
#     "A": roomA,
#     "B": roomB
# }
# ```

# Creates a dictionary to store each room’s condition. For example, it could look like this:

# ```python
# {"A": "Dirty", "B": "Clean"}
# ```

# ### 4. Choosing the starting room

# ```python
# current_location = input("Enter starting location (A/B): ").upper()
# ```

# Asks which room the agent starts in. `.upper()` converts the answer to uppercase, so entering `a` becomes `A`.

# ### 5. Creating the history

# ```python
# history = {}
# ```

# Creates an empty dictionary. It will store the action chosen for each situation, where a situation is the agent’s location and the condition of that room.

# ### 6. Showing the starting conditions

# ```python
# print("\nInitial Environment:")
# print(rooms)
# ```

# Prints the initial condition of both rooms. `\n` adds a blank line before the heading.

# ### 7. Running the agent

# ```python
# for i in range(10):
# ```

# Runs the agent’s decision process up to 10 times. The loop stops earlier if both rooms are clean.

# ```python
#     if rooms["A"] == "Clean" and rooms["B"] == "Clean":
#         print("\nBoth rooms are clean.")
#         break
# ```

# Checks whether both rooms are clean. If they are, the program displays a message and exits the loop using `break`.

# ```python
#     status = rooms[current_location]
# ```

# Gets the condition of the room where the agent is currently located.

# ```python
#     state = (current_location, status)
# ```

# Combines the current room and its condition into a tuple called `state`. For example:

# ```python
# ("A", "Dirty")
# ```

# ### 8. Checking the history and choosing an action

# ```python
#     if state in history:
#         action = history[state]
#         print("\nUsing previous experience...")
# ```

# If this situation has occurred before, the program reuses the action saved in `history`.

# ```python
#     else:
#         action = vacuum_agent(current_location, status)
#         history[state] = action
# ```

# If the situation is new, the program asks `vacuum_agent` to choose an action, then saves that action in the history.

# ### 9. Displaying the agent’s decision

# ```python
#     print(f"\nAgent is in Room {current_location}")
#     print("Room Status:", status)
#     print("Action:", action)
# ```

# Displays the agent’s current room, its condition, and the selected action. The `f` in the first print statement lets Python insert the value of `current_location` into the text.

# ### 10. Performing the action

# ```python
#     if action == "Suck":
#         rooms[current_location] = "Clean"
# ```

# If the action is `"Suck"`, the program changes the current room’s condition to `"Clean"`.

# ```python
#     elif action == "Move Right":
#         current_location = "B"
# ```

# If the agent moves right, its location becomes Room B.

# ```python
#     elif action == "Move Left":
#         current_location = "A"
# ```

# If the agent moves left, its location becomes Room A.

# ```python
#     else:
#         break
# ```

# If the action is something else, such as `"No Operation"`, the loop ends.

# ### 11. Showing the results

# ```python
# print("\nFinal Environment:")
# print(rooms)
# ```

# Prints the condition of both rooms after the agent has finished.

# ```python
# print("\nStored History:")
# for state, action in history.items():
#     print(state, "->", action)
# ```

# Prints every situation and the action saved for it.

# ## Sample input

# ```text
# Enter status of Room A (Dirty/Clean): Dirty
# Enter status of Room B (Dirty/Clean): Dirty
# Enter starting location (A/B): A
# ```

# ## What happens with this input

# 1. The agent starts in Room A, which is dirty. It chooses **Suck**, so Room A becomes clean.
# 2. It is still in Room A, now clean. It chooses **Move Right**, so it moves to Room B.
# 3. Room B is dirty. It chooses **Suck**, so Room B becomes clean.
# 4. At the start of the next loop, the program sees that both rooms are clean and stops.

# The final environment is:

# ```text
# {'A': 'Clean', 'B': 'Clean'}
# ```

# The stored history includes these situations and actions:

# ```text
# ('A', 'Dirty') -> Suck
# ('A', 'Clean') -> Move Right
# ('B', 'Dirty') -> Suck
# ```

# ## Concepts to understand

# - **Intelligent agent:** The vacuum agent observes its current room and chooses an action based on what it observes.
# - **Environment:** The environment consists of Rooms A and B and their conditions.
# - **Percept:** The agent’s percept is the room it is in and whether that room is dirty or clean.
# - **Action:** The agent can suck up dirt, move left, move right, or do nothing.
# - **Dictionary:** `rooms` stores the rooms’ conditions, while `history` stores actions for situations the agent has seen before.
# - **Loop and stopping condition:** The loop gives the agent repeated chances to act. It stops when both rooms are clean or after 10 iterations.
# - **Learning from history:** The program remembers actions for previously seen situations. In this example, the agent’s action rule is already fixed, so the history mainly shows how situations and actions are recorded.