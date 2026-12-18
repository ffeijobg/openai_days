# Code Commenter

Generates a one-line comment or docstring for a code snippet.

## Details

| Item | Value |
|---|---|
| Script | `commenter.py` |
| Function | `generate_comment(code_snippet: str) -> str` |
| Parameters | code_snippet |
| Model | `gpt-5.6-luna` |
| max_tokens | `1024` |
| temperature | `0.2` |

## Run

From the project root, with the virtual environment set up (see the root README):

```bash
cd commenter
../venv/bin/python commenter.py
```

## Expected output

A one-line comment for `calculate_area`. The function prints and returns it.

The exact wording varies by model run.
