# Quiz Generator

Generates one multiple-choice question on a topic, as JSON.

## Details

| Item | Value |
|---|---|
| Script | `quiz_generator.py` |
| Function | `generate_quiz(topic: str) -> str` |
| Parameters | topic |
| Model | `gpt-5.6-luna` |
| max_tokens | `1024` |
| temperature | `0.3` |

The API call uses a system message, which sets the JSON format and rules, and a user message, which asks for one question on the topic. `generate_quiz` returns the model's reply as a string and does not validate the JSON.

## Run

From the project root, with the virtual environment set up (see the root README):

```bash
cd structured_quiz
../venv/bin/python quiz_generator.py
```

## Expected output

For the topic `Basic Linux Commands`, a JSON array containing a single object:

```json
[
  {
    "question": "Which command lists the files in a directory?",
    "options": ["ls", "cd", "pwd", "rm"],
    "answer": "ls"
  }
]
```

The question, options and layout vary by model run.
