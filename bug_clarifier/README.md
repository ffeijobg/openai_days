# Bug Clarifier

Rewrites a vague bug report into a clear, actionable summary.

## Details

| Item | Value |
|---|---|
| Script | `bug_clarifier.py` |
| Function | `clarify_bug(description: str) -> str` |
| Parameters | description |
| Model | `gpt-5.6-luna` |
| max_tokens | `200` |
| temperature | `0.0` |

## Run

From the project root, with the virtual environment set up (see the root README):

```bash
cd bug_clarifier
../venv/bin/python bug_clarifier.py
```

## Expected output

A clarified summary of: `App keeps crashing when I click save.`

The exact wording varies by model run.
