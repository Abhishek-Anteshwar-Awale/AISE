import os
import time

from google import genai
from google.genai import errors

# ======================================
# GEMINI CONFIGURATION
# ======================================

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise SystemExit(
        "Missing GEMINI_API_KEY environment variable.\n"
        "Set it in PowerShell using:\n"
        "$env:GEMINI_API_KEY='your_key_here'"
    )

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"

# ======================================
# PROGRAM HEADER
# ======================================

print("======================================")
print(" AI UNIT TESTING AND BUG DETECTION TOOL")
print("======================================")

# ======================================
# MAIN MENU
# ======================================

print("\nSelect an operation:")
print("1. Generate Unit Test Cases")
print("2. Detect Bugs")

choice = input("\nEnter your choice (1/2): ").strip()

# ======================================
# ACCEPT SOURCE CODE
# ======================================

if choice in ("1", "2"):

    print("\nEnter your Python source code.")
    print("Type END on a new line when finished.\n")

    code_lines = []

    while True:

        line = input()

        if line.strip() == "END":
            break

        code_lines.append(line)

    code = "\n".join(code_lines)

    if not code.strip():
        raise SystemExit(
            "Source code cannot be empty."
        )

else:

    raise SystemExit(
        "Invalid choice. Please select 1 or 2."
    )

# ======================================
# CREATE PROMPT
# ======================================

if choice == "1":

    prompt = f"""
You are a professional Python software tester.

Analyze the following Python source code:

{code}

Generate unit test cases for the code.

Include:

1. Test case ID
2. Test case description
3. Input values
4. Expected output
5. Boundary test cases
6. Negative test cases
7. Invalid input cases, where applicable
8. A Python unittest implementation

Use the standard Python unittest framework.

Do not claim that the tests have been executed.
Clearly identify any assumptions about expected behavior.
"""

else:

    prompt = f"""
You are a professional Python debugging expert.

Analyze the following Python source code:

{code}

Review the code and provide:

1. Overall code analysis
2. Syntax errors
3. Logical errors
4. Potential runtime errors
5. Boundary-condition issues
6. Potential bugs
7. Explanation of each identified issue
8. Suggested corrections
9. Improved source code, if necessary

If no obvious issue is identified, state that clearly.
Do not claim that the code has been executed.
"""

# ======================================
# SEND REQUEST TO GEMINI
# ======================================

print("\nProcessing request. Please wait...\n")

response = None

for attempt in range(5):

    try:

        print(
            f"Connecting to Gemini "
            f"(Attempt {attempt + 1}/5)..."
        )

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        print("\nRequest successful!")
        break

    except errors.APIError as e:

        if e.code == 503:

            wait_time = 5 * (attempt + 1)

            print(
                "\nGemini server is currently busy."
            )

            print(
                f"Retrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)

        else:

            print("\nGemini API Error:")
            print(e)

            raise SystemExit(
                "The request could not be completed."
            )

# ======================================
# CHECK RESPONSE
# ======================================

if response is None:

    raise SystemExit(
        "\nGemini is currently unavailable.\n"
        "Please wait a few minutes and run the "
        "program again."
    )

# ======================================
# DISPLAY RESULT
# ======================================

print("\n======================================")
print("              AI RESULT")
print("======================================\n")

print(response.text)












"""
# AI Unit Testing and Bug Detection Tool

## 1. Assignment goal

This program uses the Gemini AI service to analyze Python code. It offers two options:

1. **Generate Unit Test Cases** — asks Gemini to suggest tests for the code.
2. **Detect Bugs** — asks Gemini to look for errors and suggest corrections.

The user selects an option, pastes Python code, and types `END` on a new line to finish. The program sends the code and instructions to Gemini, then displays Gemini’s response.

## 2. Conceptual explanation

The program follows these steps:

1. Reads the Gemini API key from an environment variable.
2. Shows a menu and gets the user’s choice.
3. Collects the source code line by line.
4. Builds a prompt based on the selected option.
5. Sends the prompt to Gemini.
6. If Gemini returns a server-busy error (`503`), waits and retries.
7. Prints the result.

This is an **AI-assisted** testing and debugging tool: Gemini generates suggestions based on the code and prompt. The program itself does not run the code or the generated tests.

## 3. Line-by-line code explanation

### Imports and Gemini setup

```python
import os
import time
```

Imports Python modules:

- `os` reads the API key from an environment variable.
- `time` pauses the program before a retry.

```python
from google import genai
from google.genai import errors
```

Imports the Google GenAI library, used to send prompts to Gemini, and the library’s API error types.

```python
API_KEY = os.getenv("GEMINI_API_KEY")
```

Reads the value of the `GEMINI_API_KEY` environment variable and stores it in `API_KEY`.

```python
if not API_KEY:
```

Checks whether the API key is missing or empty.

```python
    raise SystemExit(
        "Missing GEMINI_API_KEY environment variable.\n"
        "Set it in PowerShell using:\n"
        "$env:GEMINI_API_KEY='your_key_here'"
    )
```

If the key is missing, prints instructions and stops the program. `\n` adds a line break.

```python
client = genai.Client(api_key=API_KEY)
```

Creates a Gemini client using the API key. The program uses this client to send its request.

```python
MODEL_NAME = "gemini-3.5-flash-lite"
```

Stores the model name in a variable so it can be supplied when making the request.

### Program heading and menu

```python
print("======================================")
print(" AI UNIT TESTING AND BUG DETECTION TOOL")
print("======================================")
```

Displays the program’s heading.

```python
print("\nSelect an operation:")
print("1. Generate Unit Test Cases")
print("2. Detect Bugs")
```

Displays the two available options. `\n` adds a blank line before the menu heading.

```python
choice = input("\nEnter your choice (1/2): ").strip()
```

Asks the user to enter `1` or `2`. `.strip()` removes spaces at the start and end of the answer.

### Collecting the source code

```python
if choice in ("1", "2"):
```

Checks whether the user selected one of the two valid choices.

```python
    print("\nEnter your Python source code.")
    print("Type END on a new line when finished.\n")
```

Tells the user to paste Python code and type `END` on its own line when finished.

```python
    code_lines = []
```

Creates an empty list to hold the code one line at a time.

```python
    while True:
```

Starts a loop that keeps collecting lines until it reaches `break`.

```python
        line = input()
```

Reads one line of the pasted code.

```python
        if line.strip() == "END":
            break
```

Removes surrounding spaces from the line. If the remaining text is `END`, exits the loop.

```python
        code_lines.append(line)
```

Adds the line to the list of code lines.

```python
    code = "\n".join(code_lines)
```

Combines the lines into one string, placing a newline between each line.

```python
    if not code.strip():
```

Checks whether the pasted code is empty or contains only spaces.

```python
        raise SystemExit(
            "Source code cannot be empty."
        )
```

Stops the program if no code was provided.

```python
else:
    raise SystemExit(
        "Invalid choice. Please select 1 or 2."
    )
```

If the user did not choose `1` or `2`, prints an error message and stops.

### Creating the prompt for the selected task

```python
if choice == "1":
```

If the user selected `1`, creates a prompt for generating tests.

```python
    prompt = f"""
...
"""
```

Creates a multi-line f-string. The `f` allows the code stored in `{code}` to be inserted into the prompt.

The unit-testing prompt asks Gemini to analyze the code and provide:

- Test IDs and descriptions
- Input values and expected output
- Boundary, negative, and invalid-input cases
- A Python `unittest` implementation

It also asks Gemini to state its assumptions and not claim the tests were executed.

```python
else:
```

If the user selected `2`, creates a prompt for bug detection instead.

That prompt inserts the source code and asks Gemini to identify syntax, logic, runtime, boundary, and other potential issues. It also asks for explanations and corrections, and tells Gemini not to claim that the code was run.

### Sending the request to Gemini

```python
print("\nProcessing request. Please wait...\n")
```

Tells the user that the request is being processed.

```python
response = None
```

Initializes the response variable. It will hold Gemini’s response if a request succeeds.

```python
for attempt in range(5):
```

Allows up to five attempts. The values of `attempt` are `0` through `4`.

```python
    try:
```

Starts a `try` block for the API request.

```python
        print(
            f"Connecting to Gemini "
            f"(Attempt {attempt + 1}/5)..."
        )
```

Displays which attempt is running. `attempt + 1` makes the displayed count start at 1.

```python
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )
```

Sends the prompt to Gemini and stores the returned response.

```python
        print("\nRequest successful!")
        break
```

If the request succeeds, displays a message and leaves the retry loop.

```python
    except errors.APIError as e:
```

Catches an API error and stores its details in `e`.

```python
        if e.code == 503:
```

Checks whether the error code is `503`, which the program handles as a busy server.

```python
            wait_time = 5 * (attempt + 1)
```

Calculates the delay before retrying: 5 seconds after the first failure, 10 after the second, and so on.

```python
            print("\nGemini server is currently busy.")
            print(f"Retrying in {wait_time} seconds...")
```

Tells the user the server is busy and displays how long the program will wait.

```python
            time.sleep(wait_time)
```

Pauses for the calculated delay before the loop tries again.

```python
        else:
```

Handles API errors that are not code `503`.

```python
            print("\nGemini API Error:")
            print(e)
```

Prints the error details.

```python
            raise SystemExit(
                "The request could not be completed."
            )
```

Stops the program because this error is not handled with a retry.

### Checking and displaying the response

```python
if response is None:
```

Checks whether all attempts failed to produce a response.

```python
    raise SystemExit(
        "\nGemini is currently unavailable.\n"
        "Please wait a few minutes and run the "
        "program again."
    )
```

If there is no response, stops the program and asks the user to try again later.

```python
print("\n======================================")
print("              AI RESULT")
print("======================================\n")
```

Prints a heading for Gemini’s result.

```python
print(response.text)
```

Prints the text returned by Gemini.

## 4. Sample input and output

The program needs an API key set before it can contact Gemini. In PowerShell, use your own key in place of the example:

```powershell
$env:GEMINI_API_KEY='your_key_here'
```

Example session for **Generate Unit Test Cases**:

```text
Select an operation:
1. Generate Unit Test Cases
2. Detect Bugs

Enter your choice (1/2): 1

Enter your Python source code.
Type END on a new line when finished:

def add(a, b):
    return a + b
END
```

The program then asks Gemini for test cases and displays the response. The exact response depends on Gemini, but it may include tests for positive numbers, negative numbers, and boundary cases.

For **Detect Bugs**, enter `2` at the menu and paste the code in the same way.

## Key concepts for your practical exam

- The menu lets the user select a task.
- The `while` loop collects multiple lines of source code until the user types `END`.
- An **f-string** inserts the pasted code into a prompt.
- The `unittest` framework is Python’s built-in framework for writing and organizing tests.
- `try` and `except` handle API errors.
- `time.sleep()` pauses before retrying a busy-server request.
- This program asks Gemini for suggestions; it does **not** run the pasted code or verify that the generated tests pass.
"""