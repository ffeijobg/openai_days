# Review Pipeline

A two-step pipeline that uses an OpenAI model to generate a Python web scraper from a requirements file, then reviews the generated code for security and best-practice problems.

## Details

| Item | Value |
|---|---|
| Script | `review_pipeline.py` |
| Model | `gpt-5.6-luna` |
| max_tokens | `1024` (both calls) |
| temperature | `0.0` for generation, `0.5` for review |

### Functions

| Function | Parameters | Returns |
|---|---|---|
| `generate_code` | `requirements_path: str`, `output_path: str` | The generated code as a string |
| `review_code` | `code_path: str` | The review as a raw JSON string |

- **`generate_code`** reads the requirements file and asks the model for a Python script that scrapes all `<h2>` headlines from `example.com` and prints them, with imports and a main block. It writes the code to `output_path`.
- **`review_code`** reads the generated script and asks the model, acting as a senior security architect, to look for issues such as a missing `User-Agent` header or no handling of HTTP 4xx/5xx responses. It returns a JSON object of the form `{"findings": ["..."]}`. The list is empty if there are no issues. The reply is returned as-is and is not parsed or validated.

## Configuration

The OpenAI client reads two environment variables:

| Variable | Purpose |
|---|---|
| `OPENAI_API_KEY` | API key |
| `OPENAI_API_BASE` | Base URL of the API endpoint |

## Requirements

```bash
pip install openai
```

## Run

Create a `requirements.txt` in the working directory that describes what the scraper should do, then run:

```bash
cd review_pipeline
python review_pipeline.py
```

The script generates `web_scraper.py` in the current directory, reviews it, and prints the JSON result.

## Expected output

```json
{"findings": ["<issue 1>", "<issue 2>"]}
```

The findings vary between runs. The generated code is not executed or checked for correctness, and the model may wrap it in Markdown fences despite the instruction, so check `web_scraper.py` before running it.
