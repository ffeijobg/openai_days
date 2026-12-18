# PR Pipeline

A two-stage pipeline that uses an OpenAI model to simulate a public-relations workflow. A "PR specialist" call turns a product brief into a press release, then a "skeptical journalist" call reads that press release and returns the three toughest questions as JSON.

## Details

| Item | Value |
|---|---|
| Script | `pr_pipeline.py` |
| Model | `gpt-5.6-luna` |

### Functions

| Function | Parameters | Returns | max_tokens | temperature |
|---|---|---|---|---|
| `generate_press_release` | `brief_path: str`, `output_path: str` | The press release text as a string | `1500` | `0.7` |
| `analyze_press_release` | `pr_path: str` | A JSON string with a `tough_questions` list | `1500` | `0.5` |

- **`generate_press_release`** reads the product brief from `brief_path` and sends it as the user message. The system prompt is "You are a PR specialist. Based on this product brief, write an exciting, 150-word professional press release." It creates the parent directory of `output_path` if needed, saves the response there, and returns it.
- **`analyze_press_release`** reads the whole press release from `pr_path` and sends it as the user message. The system prompt is "You are a cynical, skeptical tech journalist..." and asks for the "Top 3 Toughest Questions" as a JSON object with a single key, `tough_questions`, holding a list of strings. The prompt tells the model to return only the raw JSON object, with no extra text, explanations, or Markdown code fences. The function returns the model's reply as is.

The returned JSON is not parsed or validated by the script. The press release length of about 150 words is requested in the prompt, not enforced.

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

Put `product_brief.txt` in the directory you run from (for example `/root/openaiproject`):

```bash
python pr_pipeline.py
```

The script reads `product_brief.txt`, writes `press_release.txt` in the same directory, then prints the journalist's JSON. Relative paths are used, so running from another directory raises `FileNotFoundError` unless the brief is there.

## Expected output

```json
{"tough_questions":["What specific AI model powers Project-X, how was it trained, and how will you prevent it from generating inaccurate, misleading, biased, or inappropriate emails that users might send under their own names?","What happens to users’ email content, prompts, contacts, and generated drafts—are they stored, used to train models, shared with third parties, or reviewed by humans, and what concrete security and privacy protections are in place?","How is Project-X meaningfully different from the AI writing and drafting features already built into Gmail, Outlook, and other major email clients, and what evidence do you have that it improves productivity or communication rather than simply producing generic text?"]}
```
