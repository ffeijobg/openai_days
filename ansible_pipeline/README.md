# Ansible Pipeline

A two-stage pipeline that uses an OpenAI model to write and then lint an Ansible playbook. An "Ansible expert" call turns a task description into a playbook, then an "ansible-lint" call reviews that playbook and returns the problems it finds as JSON.

## Details

| Item | Value |
|---|---|
| Script | `ansible_pipeline.py` |
| Model | `gpt-5.6-luna` |

### Functions

| Function | Parameters | Returns | max_tokens | temperature |
|---|---|---|---|---|
| `generate_playbook` | `task_path: str`, `output_path: str` | The playbook YAML as a string | `3000` | `0.0` |
| `lint_playbook` | `playbook_path: str` | A JSON string with a `lint_errors` list | `1024` | `0.1` |

- **`generate_playbook`** reads the task description from `task_path` and sends it as the user message. The system prompt is "You are an Ansible expert" and asks for a complete, valid playbook using the `apt` and `service`/`ufw` modules, as raw YAML with no Markdown fences. It strips fences if the model adds them anyway, creates the parent directory of `output_path` if needed, saves the playbook there, and returns it.
- **`lint_playbook`** reads the whole playbook from `playbook_path` and sends it as the user message. The system prompt is "You are ansible-lint" and checks for three things: tasks with no `name`, privileged tasks (such as `apt` or `service`) with no `become: yes`, and packages using `state: latest`. It returns a JSON object with a single key, `lint_errors`, holding a list of strings, or `{"lint_errors": []}` when there are no issues. The reply is returned as is.

Both functions raise a `RuntimeError` if the model returns no content, which usually means `max_tokens` is too low. The returned JSON is not parsed or validated by the script.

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

Put `task.txt` in the directory you run from (for example `/root/openaiproject`):

```bash
python ansible_pipeline.py
```

The script reads `task.txt`, writes `playbook.yaml` in the same directory, then prints the lint result. Relative paths are used, so running from another directory raises `FileNotFoundError` unless the task file is there.
