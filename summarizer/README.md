# Summarizer

Summarizes a paragraph into a single line.

## Details

| Item | Value |
|---|---|
| Script | `summarizer.py` |
| Function | `summarize(text: str) -> str` |
| Parameters | text |
| Model | `gpt-5.6-luna` |
| max_tokens | `1024` |
| temperature | `0.5` |

## Run

From the project root, with the virtual environment set up (see the root README):

```bash
cd summarizer
../venv/bin/python summarizer.py
```

## Expected output

A one-line summary of the AI paragraph.

The exact wording varies by model run.
