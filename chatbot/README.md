# Travel Guide Chatbot

Role-play chatbot that greets the user as a friendly travel guide and asks where they want to go.

## Details

| Item | Value |
|---|---|
| Script | `chatbot.py` |
| Function | `(module-level script, no function)` |
| Parameters | none (fixed `prompt`) |
| Model | `gpt-5.6-luna` |
| max_tokens | `1024` |
| temperature | `0.7` |

## Run

From the project root, with the virtual environment set up (see the root README):

```bash
cd chatbot
../venv/bin/python chatbot.py
```

## Expected output

A friendly greeting asking for a destination.

The exact wording varies by model run.
