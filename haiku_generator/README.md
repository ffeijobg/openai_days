# Haiku Generator

Generates a 5-7-5 haiku about a given topic.

## Details

| Item | Value |
|---|---|
| Script | `haiku_generator.py` |
| Function | `generate_haiku(topic: str) -> str` |
| Parameters | topic |
| Model | `gpt-5.6-luna` |
| max_tokens | `1024` |
| temperature | `0.0` |

## Run

From the project root, with the virtual environment set up (see the root README):

```bash
cd haiku_generator
../venv/bin/python haiku_generator.py
```

## Expected output

A three-line haiku about `sky`.

The exact wording varies by model run.
