# Incident Pipeline

A three-stage pipeline that uses an OpenAI model to turn a Prometheus alert into an incident response playbook. A "PagerDuty Bot" call parses the alert into a service name and a symptom, a "Service Catalog API" call returns the service's downstream dependencies, and an "Incident Commander" call writes a step-by-step playbook in Markdown.

## Details

| Item | Value |
|---|---|
| Script | `incident_pipeline.py` |
| Model | `gpt-5.6-luna` |

### Functions

| Function | Parameters | Returns | max_tokens | temperature |
|---|---|---|---|---|
| `parse_alert` | `alert_content: str` | A JSON string with `service_name` and `symptom` | `500` | `0.0` |
| `get_dependencies` | `service_name: str` | A JSON list string of dependencies | `100` | `0.0` |
| `generate_playbook` | `symptom: str`, `dependencies: list` | The playbook as a Markdown string | `1500` | `0.3` |

- **`parse_alert`** sends the alert text as the user message. If `alert_content` is empty, it reads `prometheus_alert.txt` itself. The system prompt is "You are a PagerDuty Bot" and asks for a JSON object with exactly two keys, `service_name` and `symptom`, as raw JSON only. It strips Markdown fences if the model adds them anyway.
- **`get_dependencies`** asks the "Service Catalog API" for the direct downstream dependencies of the given service. The prompt states that the only correct dependencies are `payment-service` and `inventory-db`, and the reply must be the raw JSON list `["payment-service", "inventory-db"]`. It strips fences if needed.
- **`generate_playbook`** sends the symptom and the comma-separated dependencies. The system prompt is "You are an Incident Commander" and asks for a step-by-step incident response playbook in Markdown. The playbook must start with a `## Problem` section that restates the exact symptom, and it must name both `payment-service` and `inventory-db`.

The `__main__` block chains the three calls: it parses the JSON from `parse_alert`, passes `service_name` to `get_dependencies`, parses that JSON list, passes the `symptom` and the list to `generate_playbook`, and prints the playbook. The JSON replies are parsed with `json.loads`, so a reply that is not valid JSON raises an exception. The "must start with `## Problem`" and "must name both dependencies" rules are requested in the prompt, not enforced.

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

Put `prometheus_alert.txt` in the directory you run from (for example `/root/openaiproject`):

```bash
python incident_pipeline.py
```

The script reads `prometheus_alert.txt` and prints the Markdown playbook. Relative paths are used, so running from another directory raises `FileNotFoundError` unless the alert file is there.

## Example

`prometheus_alert.txt`:

```
ALERT: P99 Latency High
STATUS: FIRING
SERVICE: checkout-service
SYMPTOM: 5% of requests are taking > 3s.
DETAILS: This is affecting all customers.
```

Expected output (wording and length vary between runs) starts with:

```markdown
## Problem

5% of requests are taking > 3s. The affected request path has downstream dependencies on **payment-service** and **inventory-db**.

## 1. Declare and Assign Roles
...
```
