# Translator

Translates English text into a target language (run for Spanish and French).

## Details

| Item | Value |
|---|---|
| Script | `translator.py` |
| Function | `translate_to_language(text: str, language: str) -> str` |
| Parameters | text, language |
| Model | `gpt-5.6-luna` |
| max_tokens | `1024` |
| temperature | `0.7` |

## Run

From the project root, with the virtual environment set up (see the root README):

```bash
cd translator
../venv/bin/python translator.py
```

## Expected output

Spanish and French translations of `Good morning, how are you?`, labeled.

The exact wording varies by model run.
