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

MODEL_NAME = "gemini-3.8-flash"


# ======================================
# PROGRAM HEADER
# ======================================

print("======================================")
print("       AI CODE GENERATOR & REVIEWER")
print("======================================")


# ======================================
# GET OPERATION
# ======================================

operation = input(
    "\nEnter operation "
    "(Generate / Review / Generate and Review): "
).strip().lower()


valid_operations = {
    "generate",
    "review",
    "generate and review"
}


if operation not in valid_operations:
    raise SystemExit(
        "Invalid operation.\n"
        "Please enter: Generate, Review, or Generate and Review"
    )


# ======================================
# GENERATE SOURCE CODE
# ======================================

if operation in {"generate", "generate and review"}:

    problem = input(
        "\nEnter the programming problem or requirement: "
    ).strip()

    if not problem:
        raise SystemExit(
            "Programming problem cannot be empty."
        )


    language = input(
        "\nEnter programming language "
        "(Python / Java / C++ / JavaScript): "
    ).strip()


    # ======================================
    # CREATE CODE GENERATION PROMPT
    # ======================================

    generation_prompt = f"""
You are an expert software developer.

Generate clean, correct, and efficient source code
for the following programming requirement.

Programming Language:
{language}

Problem / Requirement:
{problem}

Requirements:

1. Provide complete executable source code.
2. Use clear variable and function names.
3. Follow good programming practices.
4. Add useful comments where required.
5. Handle common input errors where appropriate.
6. Do not include unnecessary explanations.
7. Return the source code in a proper code block.
"""


    # ======================================
    # SEND GENERATION REQUEST
    # ======================================

    print(
        "\nGenerating source code. Please wait...\n"
    )

    response = None


    for attempt in range(5):

        try:

            print(
                f"Connecting to Gemini "
                f"(Attempt {attempt + 1}/5)..."
            )


            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=generation_prompt
            )


            print("\nCode generation successful!")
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
                    "The code generation request "
                    "could not be completed."
                )


    # ======================================
    # CHECK GENERATION RESPONSE
    # ======================================

    if response is None:

        raise SystemExit(
            "\nGemini is currently unavailable.\n"
            "Please wait a few minutes and run "
            "the program again."
        )


    generated_code = response.text


    # ======================================
    # DISPLAY GENERATED CODE
    # ======================================

    print("\n======================================")
    print("          GENERATED SOURCE CODE")
    print("======================================\n")

    print(generated_code)


# ======================================
# REVIEW EXISTING CODE
# ======================================

if operation == "review":

    print(
        "\nPaste the source code below."
    )

    print(
        "Type END on a new line when finished:\n"
    )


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


    language = input(
        "\nEnter programming language "
        "(Python / Java / C++ / JavaScript): "
    ).strip()


# ======================================
# REVIEW GENERATED CODE
# ======================================

elif operation == "generate and review":

    code = generated_code


# ======================================
# CODE REVIEW
# ======================================

if operation in {"review", "generate and review"}:


    review_prompt = f"""
You are an expert software engineer and code reviewer.

Review the following {language} source code.

SOURCE CODE:
{code}

Perform a detailed code review.

Check the code for:

1. Syntax Errors
2. Logical Errors
3. Runtime Errors
4. Bugs
5. Security Issues
6. Performance Issues
7. Code Quality
8. Readability
9. Maintainability
10. Best Practices

Provide the review using the following structure:

1. Overall Assessment
2. Syntax Issues
3. Logical Issues
4. Bugs
5. Security Issues
6. Performance Issues
7. Code Quality
8. Suggested Improvements
9. Improved Code

If there are no issues in a category,
write "No major issues found."

At the end, provide a short summary
of the overall code quality.
"""


    # ======================================
    # SEND REVIEW REQUEST
    # ======================================

    print(
        "\nPerforming code review. Please wait...\n"
    )


    review_response = None


    for attempt in range(5):

        try:

            print(
                f"Connecting to Gemini "
                f"(Attempt {attempt + 1}/5)..."
            )


            review_response = client.models.generate_content(
                model=MODEL_NAME,
                contents=review_prompt
            )


            print("\nCode review successful!")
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
                    "The code review request "
                    "could not be completed."
                )


    # ======================================
    # CHECK REVIEW RESPONSE
    # ======================================

    if review_response is None:

        raise SystemExit(
            "\nGemini is currently unavailable.\n"
            "Please try again later."
        )


    # ======================================
    # DISPLAY CODE REVIEW
    # ======================================

    print("\n======================================")
    print("             CODE REVIEW")
    print("======================================\n")

    print(review_response.text)


# ======================================
# PROGRAM END
# ======================================

print("\n======================================")
print("             PROGRAM END")
print("======================================")

















"""
# AI Code Generator and Reviewer

## 1. Assignment goal

This program uses the Gemini AI service for two tasks:

- **Generate:** Create source code from a programming problem.
- **Review:** Examine source code and report possible problems and improvements.
- **Generate and Review:** Generate code, then review that generated code.

The program asks for the user’s choice, collects the required information, sends instructions to Gemini, and prints the response.

To run it, you need a Gemini API key stored in an environment variable named `GEMINI_API_KEY`, the Google GenAI Python package installed, and an internet connection.

## 2. Conceptual explanation

The program has three main paths:

| Selected operation | What the program asks for | What it sends Gemini |
|---|---|---|
| `Generate` | A programming problem and language | A request to write code |
| `Review` | Existing code and language | A request to review the code |
| `Generate and Review` | A programming problem and language | First a code-generation request, then a review request for the generated code |

The program also checks that the operation is valid and that required text is not blank. If Gemini reports that its server is busy with error code `503`, the program waits and retries, up to five times.

An **API** lets one program request a service from another. Here, this Python program sends prompts to Gemini and receives generated text back.

## 3. Line-by-line explanation

### Imports and Gemini setup

```python
import os
import time
```

Imports Python modules:

- `os` reads the API key from an environment variable.
- `time` pauses the program before retrying a request.

```python
from google import genai
from google.genai import errors
```

Imports the Google GenAI library for sending requests to Gemini, plus its API error types for handling request failures.

```python
API_KEY = os.getenv("GEMINI_API_KEY")
```

Reads the value of the `GEMINI_API_KEY` environment variable and saves it in `API_KEY`.

```python
if not API_KEY:
```

Checks whether the key is missing or empty.

```python
    raise SystemExit(
        "Missing GEMINI_API_KEY environment variable.\n"
        "Set it in PowerShell using:\n"
        "$env:GEMINI_API_KEY='your_key_here'"
    )
```

If the key is missing, prints instructions and stops the program. `\n` means “start a new line.”

```python
client = genai.Client(api_key=API_KEY)
```

Creates a Gemini client that will use the API key to send requests.

```python
MODEL_NAME = "gemini-3.8-flash"
```

Stores the model name that will be passed to the Gemini client.

### Program heading

```python
print("======================================")
print("       AI CODE GENERATOR & REVIEWER")
print("======================================")
```

Displays the program’s title.

### Asking which operation to perform

```python
operation = input(
    "\nEnter operation "
    "(Generate / Review / Generate and Review): "
).strip().lower()
```

Asks the user which task to perform. `.strip()` removes extra spaces at the beginning and end, and `.lower()` converts the answer to lowercase. For example, `Generate` becomes `generate`.

```python
valid_operations = {
    "generate",
    "review",
    "generate and review"
}
```

Creates a set of the three accepted choices.

```python
if operation not in valid_operations:
```

Checks whether the user entered something outside the accepted choices.

```python
    raise SystemExit(
        "Invalid operation.\n"
        "Please enter: Generate, Review, or Generate and Review"
    )
```

If the choice is invalid, prints an error message and stops.

### Generating source code

```python
if operation in {"generate", "generate and review"}:
```

Runs this section if the user chose either `Generate` or `Generate and Review`.

```python
    problem = input(
        "\nEnter the programming problem or requirement: "
    ).strip()
```

Asks what problem the code should solve and removes extra spaces around the answer.

```python
    if not problem:
```

Checks whether the user left the problem description blank.

```python
        raise SystemExit(
            "Programming problem cannot be empty."
        )
```

Stops the program if the description is blank.

```python
    language = input(
        "\nEnter programming language "
        "(Python / Java / C++ / JavaScript): "
    ).strip()
```

Asks which programming language to use and removes extra surrounding spaces.

### Creating the code-generation prompt

```python
generation_prompt = f"""
...
"""
```

Creates a multi-line f-string containing instructions for Gemini. An f-string can insert variable values into its text.

```text
You are an expert software developer.
```

Asks Gemini to respond as a software developer.

```text
Programming Language:
{language}
```

Inserts the language chosen by the user.

```text
Problem / Requirement:
{problem}
```

Inserts the programming problem entered by the user.

The numbered requirements ask Gemini to return complete code, use clear names and good practices, include useful comments, handle common input errors where appropriate, avoid unnecessary explanations, and format the code in a code block.

### Sending the generation request

```python
print(
    "\nGenerating source code. Please wait...\n"
)
```

Displays a message while code generation is being attempted.

```python
response = None
```

Creates a variable for the Gemini response. It starts as `None`, meaning no response has been received yet.

```python
for attempt in range(5):
```

Starts a loop for up to five attempts. `attempt` takes values from `0` through `4`.

```python
    try:
```

Starts a `try` block for the request. Errors that match the following `except` block can be handled.

```python
        print(
            f"Connecting to Gemini "
            f"(Attempt {attempt + 1}/5)..."
        )
```

Displays the attempt number. The code adds `1` because counting from zero is less natural for the user.

```python
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=generation_prompt
        )
```

Sends the generation prompt to the specified Gemini model and stores the response.

```python
        print("\nCode generation successful!")
        break
```

If the request succeeds, prints a message and exits the retry loop with `break`.

```python
    except errors.APIError as e:
```

Catches an API error and stores its details in `e`.

```python
        if e.code == 503:
```

Checks whether the error code is `503`, which this program treats as the server being busy.

```python
            wait_time = 5 * (attempt + 1)
```

Calculates a longer wait for each retry: 5 seconds, then 10, and so on.

```python
            print(
                "\nGemini server is currently busy."
            )
```

Tells the user that the Gemini server is busy.

```python
            print(
                f"Retrying in {wait_time} seconds..."
            )
```

Shows how long the program will wait before its next attempt.

```python
            time.sleep(wait_time)
```

Pauses the program for the calculated number of seconds.

```python
        else:
```

Handles API errors whose code is not `503`.

```python
            print("\nGemini API Error:")
            print(e)
```

Prints an error heading and the error details.

```python
            raise SystemExit(
                "The code generation request "
                "could not be completed."
            )
```

Stops the program because this kind of error is not retried.

### Checking and displaying generated code

```python
if response is None:
```

Checks whether no response was received after the attempts.

```python
    raise SystemExit(
        "\nGemini is currently unavailable.\n"
        "Please wait a few minutes and run "
        "the program again."
    )
```

If there was no response, stops the program and asks the user to try again later.

```python
generated_code = response.text
```

Extracts the text from Gemini’s response and stores it in `generated_code`.

```python
print("\n======================================")
print("          GENERATED SOURCE CODE")
print("======================================\n")
print(generated_code)
```

Displays a heading and then prints the generated code.

### Reviewing code entered by the user

```python
if operation == "review":
```

Runs this section only if the user chose `Review`.

```python
print("\nPaste the source code below.")
print("Type END on a new line when finished:\n")
```

Tells the user to paste code and type `END` on its own line when they have finished.

```python
code_lines = []
```

Creates an empty list to collect the lines of code.

```python
while True:
```

Starts a loop that continues until the program reaches `break`.

```python
    line = input()
```

Reads one line of the pasted code.

```python
    if line.strip() == "END":
        break
```

Removes surrounding spaces from the line. If the remaining text is `END`, stops collecting code.

```python
    code_lines.append(line)
```

Adds the entered line to the list.

```python
code = "\n".join(code_lines)
```

Combines the collected lines into one string, placing a newline between each line.

```python
if not code.strip():
```

Checks whether the collected code is empty or contains only spaces.

```python
    raise SystemExit(
        "Source code cannot be empty."
    )
```

Stops the program if no code was pasted.

```python
language = input(
    "\nEnter programming language "
    "(Python / Java / C++ / JavaScript): "
).strip()
```

Asks which programming language the pasted code uses.

### Using the generated code for review

```python
elif operation == "generate and review":
    code = generated_code
```

If the user selected `Generate and Review`, assigns the code generated earlier to `code`. That lets the review section review the newly generated code.

### Creating and sending the code review

```python
if operation in {"review", "generate and review"}:
```

Runs the review section if the user chose either `Review` or `Generate and Review`.

```python
review_prompt = f"""
...
"""
```

Creates another multi-line f-string, this time with instructions for reviewing code.

```text
Review the following {language} source code.
```

Inserts the selected programming language.

```text
SOURCE CODE:
{code}
```

Inserts the code to be reviewed. For `Review`, this is the code the user pasted. For `Generate and Review`, this is the code Gemini generated earlier.

The rest of the prompt asks Gemini to check for syntax, logic, runtime, security, performance, and code-quality issues. It also asks for a structured response with an overall assessment, issues, improvements, and improved code.

```python
print(
    "\nPerforming code review. Please wait...\n"
)
```

Tells the user that the review is starting.

```python
review_response = None
```

Initializes a variable to hold Gemini’s code-review response.

```python
for attempt in range(5):
```

Allows up to five attempts to send the review request.

The `try`/`except` section works like the generation retry section:

```python
review_response = client.models.generate_content(
    model=MODEL_NAME,
    contents=review_prompt
)
```

Sends the review prompt to Gemini.

If the request succeeds, the program prints a success message and exits the loop. If the API returns a `503` error, it displays a message, waits, and retries. If it returns another API error, it prints the error and stops.

```python
if review_response is None:
```

Checks whether the review request never produced a response.

```python
    raise SystemExit(
        "\nGemini is currently unavailable.\n"
        "Please try again later."
    )
```

Stops the program and displays a message if Gemini did not return a review.

```python
print("\n======================================")
print("             CODE REVIEW")
print("======================================\n")
print(review_response.text)
```

Prints a heading and the review text from Gemini.

### Ending the program

```python
print("\n======================================")
print("             PROGRAM END")
print("======================================")
```

Displays a final message when the program reaches the end.

## 4. Sample input and output

### Example: Generate code

Sample responses to the prompts:

```text
Enter operation (Generate / Review / Generate and Review): Generate

Enter the programming problem or requirement: Write a program to add two numbers.

Enter programming language (Python / Java / C++ / JavaScript): Python
```

The program sends those details to Gemini. The exact generated code depends on Gemini’s response. It could be a short Python program that reads two numbers, adds them, and displays the result.

### Example: Review existing code

When asked to paste code, the user might enter:

```python
a = 4
b = 7
print(a + b)
END
```

Then provide the language:

```text
Python
```

The program sends the code to Gemini and prints its review.

### Example: Generate and Review

The user enters a programming problem and language. The program first prints Gemini’s generated code, then sends that generated code to Gemini for review and prints the review.

The program’s output depends on the response returned by Gemini.

## Key points for your practical exam

- The program has three operations: generate code, review code, or do both.
- `input()` collects information from the user.
- `.strip()` removes surrounding spaces; `.lower()` makes the operation choice lowercase.
- The program uses **f-strings** to insert the user’s information and code into prompts.
- `client.models.generate_content()` sends prompts to Gemini.
- `try` and `except` handle API errors; `time.sleep()` pauses before retrying a busy-server error.
- In review mode, the user types `END` to signal that they have finished pasting code.

**One detail to remember:** the language is required for both generation and review, but this code does not check whether the language field is blank or whether it matches one of the example languages.
"""