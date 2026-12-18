# Bullet Converter

Converts a paragraph into short, meaningful bullet points.

## Details

| Item | Value |
|---|---|
| Script | `converter.py` |
| Function | `convert_to_bullets(text: str) -> str` |
| Parameters | text |
| Model | `gpt-5.6-luna` |
| max_tokens | `1024` |
| temperature | `0.1` |

## Run

From the project root, with the virtual environment set up (see the root README):

```bash
cd converter
../venv/bin/python converter.py
```

## Expected output

A bulleted list summarizing the AI paragraph.

The exact wording varies by model run.
