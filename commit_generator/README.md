# Commit Generator

Generates a one-line commit message from a description of changes.

## Details

| Item | Value |
|---|---|
| Script | `commit_generator.py` |
| Function | `generate_commit(changes: str) -> str` |
| Parameters | changes |
| Model | `gpt-5.6-luna` |
| max_tokens | `1024` |
| temperature | `0.0` |

## Run

From the project root, with the virtual environment set up (see the root README):

```bash
cd commit_generator
../venv/bin/python commit_generator.py
```

## Expected output

A single commit message in the format `<type>: <subject>`, where the type is `feat`, `fix` or `docs` and the subject is under 50 characters. For the sample input, something like `feat: add user registration endpoint`.

The exact wording varies by model run.
