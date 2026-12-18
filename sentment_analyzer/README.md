# Sentiment Analyzer

Classifies a text as Positive, Negative or Neutral and gives a short reason.

## Details

| Item | Value |
|---|---|
| Script | `sentment_analyzer.py` |
| Function | `analyze_sentiment(text: str) -> str` |
| Parameters | text |
| Model | `gpt-5.6-luna` |
| max_tokens | `1024` |
| temperature | `0.0` |

`analyze_sentiment` returns the model's reply as a string. The script then extracts the label and the reason from it with regular expressions, and raises `ValueError` if either is missing.

## Run

From the project root, with the virtual environment set up (see the root README):

```bash
cd sentment_analyzer
../venv/bin/python sentment_analyzer.py
```

## Expected output

For the sample text `I am really happy with the new update!`:

```
Sentiment: Positive
Reason: <short explanation>
```

The exact wording of the reason varies by model run.
