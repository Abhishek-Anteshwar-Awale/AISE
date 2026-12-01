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

MODEL_NAME = "models/gemini-3.5-flash-lite"

# ======================================
# PROGRAM HEADER
# ======================================

print("======================================")
print("     AI SOFTWARE DOCUMENTATION TOOL")
print("======================================")


# ======================================
# GET PROJECT DESCRIPTION
# ======================================

project = input(
    "\nEnter your project description: "
).strip()

if not project:
    raise SystemExit(
        "Project description cannot be empty."
    )


# ======================================
# GET DOCUMENT TYPE
# ======================================

document_type = input(
    "\nEnter document type "
    "(SRS / User Stories / Documentation): "
).strip().lower()


valid_types = {
    "srs",
    "user stories",
    "documentation"
}

if document_type not in valid_types:
    raise SystemExit(
        "Invalid document type.\n"
        "Please enter: SRS, User Stories, or Documentation"
    )


# ======================================
# CREATE PROMPT
# ======================================

prompt = f"""
You are a professional Software Requirements Engineer.

Project Description:
{project}

Generate a {document_type} for the above software project.

If the document type is SRS, include:

1. Introduction
2. Purpose
3. Scope
4. User Roles
5. Functional Requirements
6. Non-Functional Requirements
7. System Features
8. External Interface Requirements
9. Database Requirements
10. Security Requirements
11. System Constraints
12. Conclusion

If the document type is User Stories, include:

- User Story ID
- User Role
- User Story
- Acceptance Criteria

If the document type is Documentation, include:

- Project Overview
- Features
- Technologies Used
- System Modules
- User Roles
- System Workflow
- Installation Requirements
- Conclusion

Use simple, clear, professional,
and well-structured language.
"""


# ======================================
# SEND REQUEST TO GEMINI
# ======================================

print("\nGenerating document. Please wait...\n")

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

        print("\nGeneration successful!")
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
print("        GENERATED DOCUMENT")
print("======================================\n")

print(response.text)








"""
# AI Software Documentation Tool

## 1. Assignment goal

The goal of this program is to generate a software document using the **Gemini AI service**. The user enters:

1. A description of a software project.
2. The type of document they want: an SRS, user stories, or general documentation.

The program checks the inputs, builds instructions for Gemini, sends the request, and prints Gemini’s response.

To run it, the computer needs:

- A Gemini API key stored as an environment variable named `GEMINI_API_KEY`.
- The Google GenAI Python package installed.
- An internet connection to contact Gemini.

## 2. Conceptual explanation

The program follows this sequence:

1. **Prepare:** Import tools for environment variables, delays, and Gemini.
2. **Configure:** Read the API key and create a Gemini client.
3. **Get details:** Ask the user for a project description and document type.
4. **Validate:** Stop if the description is blank or the document type is not one of the three supported types.
5. **Build a prompt:** Combine the user’s project description and document type with instructions about what the document should include.
6. **Send the request:** Ask Gemini to generate the document. If Gemini returns a server-busy error (code `503`), wait and try again.
7. **Display the result:** Print the generated document.

An **API** is a way for one program to ask another service to do something. Here, this Python program sends a request to Gemini and receives generated text in response.

## 3. Line-by-line code explanation

### Imports

```python
import os
```

Imports Python’s `os` module. This code uses it to read an environment variable containing the API key.

```python
import time
```

Imports the `time` module, which the program uses to pause before retrying a request.

```python
from google import genai
from google.genai import errors
```

Imports the Google GenAI library to communicate with Gemini, and its `errors` module to handle API errors.

### Reading the API key

```python
API_KEY = os.getenv("GEMINI_API_KEY")
```

Looks for an environment variable named `GEMINI_API_KEY` and stores its value in `API_KEY`. The secret key is kept outside the Python code.

```python
if not API_KEY:
```

Checks whether the environment variable is missing or empty.

```python
    raise SystemExit(
        "Missing GEMINI_API_KEY environment variable.\n"
        "Set it in PowerShell using:\n"
        "$env:GEMINI_API_KEY='your_key_here'"
    )
```

If there is no API key, stops the program and prints instructions for setting one in PowerShell. The `\n` characters add line breaks to the message.

```python
client = genai.Client(api_key=API_KEY)
```

Creates a Gemini client and supplies the API key. The client is used later to send a request.

```python
MODEL_NAME = "models/gemini-3.5-flash-lite"
```

Stores the model name in a variable. The request uses this value to specify which Gemini model to contact.

### Displaying the program heading

```python
print("======================================")
print("     AI SOFTWARE DOCUMENTATION TOOL")
print("======================================")
```

Prints a heading to show the program’s name.

### Getting the project description

```python
project = input(
    "\nEnter your project description: "
).strip()
```

Asks the user to describe their project. `.strip()` removes extra spaces from the beginning and end of the response.

```python
if not project:
```

Checks whether the description is empty after those extra spaces are removed.

```python
    raise SystemExit(
        "Project description cannot be empty."
    )
```

Stops the program and displays a message if the user did not enter a project description.

### Getting and checking the document type

```python
document_type = input(
    "\nEnter document type "
    "(SRS / User Stories / Documentation): "
).strip().lower()
```

Asks which kind of document the user wants. `.strip()` removes surrounding spaces, and `.lower()` converts the answer to lowercase. For example, `SRS` becomes `srs`.

```python
valid_types = {
    "srs",
    "user stories",
    "documentation"
}
```

Creates a set containing the three document types the program accepts.

```python
if document_type not in valid_types:
```

Checks whether the entered type is missing from the set.

```python
    raise SystemExit(
        "Invalid document type.\n"
        "Please enter: SRS, User Stories, or Documentation"
    )
```

If the type is not supported, stops the program and tells the user which choices are accepted.

### Creating the prompt for Gemini

```python
prompt = f"""
...
"""
```

Creates a multi-line **f-string** named `prompt`. The `f` lets Python insert variable values, such as `{project}` and `{document_type}`, into the text sent to Gemini.

The lines inside the string tell Gemini what role to take, provide the project description, and explain what sections to include.

```text
You are a professional Software Requirements Engineer.
```

Asks Gemini to respond from the perspective of a software requirements engineer.

```text
Project Description:
{project}
```

Inserts the description entered by the user.

```text
Generate a {document_type} for the above software project.
```

Inserts the requested document type, such as `srs`, and asks Gemini to generate it.

The next instructions list the sections Gemini should include:

- For an **SRS**, the prompt asks for sections such as purpose, scope, requirements, interfaces, and security.
- For **User Stories**, it asks for a story ID, role, story, and acceptance criteria.
- For **Documentation**, it asks for an overview, features, technologies, modules, workflow, and installation requirements.

```text
Use simple, clear, professional,
and well-structured language.
```

Asks Gemini to make the generated document readable and organized.

### Sending the request and retrying

```python
print("\nGenerating document. Please wait...\n")
```

Tells the user that generation is starting. The `\n` characters add blank lines.

```python
response = None
```

Initializes `response` as `None`. It will hold Gemini’s response if a request succeeds.

```python
for attempt in range(5):
```

Allows up to five attempts. `attempt` takes the values `0`, `1`, `2`, `3`, and `4`.

```python
    try:
```

Starts a `try` block. The program will attempt the API request and handle certain errors if it fails.

```python
        print(
            f"Connecting to Gemini "
            f"(Attempt {attempt + 1}/5)..."
        )
```

Prints which attempt is running. `attempt + 1` is used because people usually count attempts from 1, while Python’s `range(5)` starts counting from 0.

```python
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )
```

Sends the prompt to the selected model and saves the response.

```python
        print("\nGeneration successful!")
        break
```

If the request succeeds, prints a message and uses `break` to end the retry loop.

```python
    except errors.APIError as e:
```

Catches an API error and stores it in the variable `e`.

```python
        if e.code == 503:
```

Checks whether the error code is `503`, which this program treats as the Gemini server being busy.

```python
            wait_time = 5 * (attempt + 1)
```

Calculates how long to wait before trying again: 5 seconds after attempt 1, 10 after attempt 2, and so on.

```python
            print(
                "\nGemini server is currently busy."
            )
```

Tells the user the server is busy.

```python
            print(
                f"Retrying in {wait_time} seconds..."
            )
```

Displays the planned waiting time.

```python
            time.sleep(wait_time)
```

Pauses the program for that many seconds.

```python
        else:
```

Handles API errors with a code other than `503`.

```python
            print("\nGemini API Error:")
            print(e)
```

Displays an error heading and the error details.

```python
            raise SystemExit(
                "The request could not be completed."
            )
```

Stops the program after an API error that it does not retry.

### Checking whether a response was received

```python
if response is None:
```

Checks whether none of the attempts produced a response.

```python
    raise SystemExit(
        "\nGemini is currently unavailable.\n"
        "Please wait a few minutes and run the "
        "program again."
    )
```

If no response was received, stops the program and asks the user to try again later.

### Displaying the generated document

```python
print("\n======================================")
print("        GENERATED DOCUMENT")
print("======================================\n")
```

Prints a heading before the generated content.

```python
print(response.text)
```

Prints the text returned by Gemini.

## 4. Sample input and output

Before running the program, set the API key in PowerShell. Replace the example text with your actual key:

```powershell
$env:GEMINI_API_KEY='your_key_here'
```

Then, sample responses to the program prompts could be:

```text
Enter your project description: A library management system for tracking books, members, and loans.
Enter document type (SRS / User Stories / Documentation): SRS
```

The program displays a connection message and then a generated document. The exact content depends on Gemini’s response. It might begin like this:

```text
======================================
        GENERATED DOCUMENT
======================================

1. Introduction
...
2. Purpose
...
```

## Important behavior to understand

This code retries when it receives a `503` error. After **all five** attempts return `503`, it will still wait after the final attempt before reaching the “Gemini is currently unavailable” message. Also, any error other than `503` ends the program immediately.

For a practical exam, you can explain the main idea like this: **“The program collects a project description and document type, validates them, builds a prompt, sends it to Gemini through an API, retries if the server is busy, and prints the generated document.”**
"""
