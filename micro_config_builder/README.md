# Micro Config Builder

A two-step pipeline that uses an OpenAI model to generate a Kubernetes Deployment YAML file for nginx, then checks that the saved file is syntactically valid YAML.

## Details

| Item | Value |
|---|---|
| Script | `config_builder.py` |
| Model | `gpt-5.6-luna` |
| max_tokens | `1024` |
| temperature | `0.2` |

### Functions

| Function | Parameters | Returns |
|---|---|---|
| `generate_yaml` | `prompt: str`, `output_path: str` | The generated YAML as a string |
| `validate_yaml` | `file_path: str` | `True` if the file is valid YAML, otherwise `False` |

- **`generate_yaml`** sends the model a system message ("Generate a valid Kubernetes Deployment YAML file for deployment for nginx. Respond ONLY with raw YAML.") and your natural-language `prompt` as the user message. It strips Markdown fences if the model adds them, creates the parent directory of `output_path` if needed, and writes the YAML to that path.
- **`validate_yaml`** reads the file and parses it with `yaml.safe_load_all`, so multi-document files (`---` separators) are accepted. If the file is missing or malformed, it prints the error and returns `False`.

The check is syntax only. It does not confirm the file is a valid Kubernetes manifest.

## Configuration

The OpenAI client reads two environment variables:

| Variable | Purpose |
|---|---|
| `OPENAI_API_KEY` | API key |
| `OPENAI_API_BASE` | Base URL of the API endpoint |

## Requirements

```bash
pip install openai pyyaml
```

## Run

```bash
cd micro_config_builder
python config_builder.py
```

The script generates `/root/openaiproject/deployment.yaml`, validates it, and prints the result. Change `yaml_path` in the `__main__` block to write somewhere else, for example on Windows.

## Expected output

```
VALID
```

If the generated file does not parse, the script prints the parser error and then `INVALID`.
