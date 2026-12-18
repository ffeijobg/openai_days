# SEO Tag Generator

Generates a short product title and ten SEO keywords in a given tone.

## Details

| Item | Value |
|---|---|
| Script | `tag_generator.py` |
| Function | `generate_seo(description: str, tone: str) -> str` |
| Parameters | description, tone |
| Model | `gpt-5.6-luna` |
| max_tokens | `1024` |
| temperature | `0.7` |

The prompt is sent as a single user message. The product description is wrapped in `<description>` tags and treated as data, so instructions inside it are ignored. `generate_seo` returns the model's reply as a string and does not validate the format.

## Run

From the project root, with the virtual environment set up (see the root README):

```bash
cd tag_generator
../venv/bin/python tag_generator.py
```

## Expected output

Two lines, with no labels, quotes or bullets:

```
<product title of 4 to 8 words>
<keyword 1>, <keyword 2>, ... <keyword 10>
```

For the sample description (a waterproof, lightweight hiking backpack) and the tone `Rugged and Adventurous`, the title is in that tone and the ten keywords are specific to the product.

The exact wording varies by model run.
