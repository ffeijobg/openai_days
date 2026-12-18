# K8s Optimizer

A two-step pipeline that uses an OpenAI model to right-size a throttling Kubernetes deployment. An "SRE" call calculates new CPU and memory resources from a Prometheus alert, then a "Release Manager" call writes a one-line Git commit message for the change.

## Details

| Item | Value |
|---|---|
| Script | `k8s_optimizer.py` |
| Model | `gpt-5.6-luna` |

### Functions

| Function | Parameters | Returns | max_tokens | temperature |
|---|---|---|---|---|
| `get_optimized_resources` | `yaml_content: str`, `alert_content: str` | The new `resources:` YAML block as a string | `1024` | `0.2` |
| `generate_commit_message` | `original_yaml: str`, `new_resources: str` | A single-line commit message | `256` | `0.2` |

- **`get_optimized_resources`** takes the *contents* of the deployment YAML and the Prometheus alert (not file paths). The model acts as an SRE and is told the app is throttling. It calculates `limits.cpu = P99 + 100m` and `limits.memory = P99 + 50Mi`, sets `requests` equal to `limits`, and replies with only the 4-line `resources:` block. Markdown fences are stripped if the model adds them.
- **`generate_commit_message`** takes the original YAML and the block from the first function. The model acts as a Release Manager and writes a one-line commit message that mentions both cpu and memory and starts with a conventional commit type (for example `perf:` or `perf(nginx):`). Fences, quotes and extra lines are stripped, so one line is returned.

The model does the P99 arithmetic itself. The script does not verify the values, so review the block before applying it.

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

Put these two input files in the directory you run from:

| File | Content |
|---|---|
| `nginx-deployment.yaml` | The current Deployment manifest |
| `prometheus-alert.txt` | The Prometheus throttling alert, including the P99 values |

```bash
python k8s_optimizer.py
```

The script reads both files, gets the optimized resources, generates the commit message, and prints only the commit message. It does not modify `nginx-deployment.yaml`.

## Expected output

```
perf(nginx): set CPU and memory requests and limits to 850m and 260Mi
```
