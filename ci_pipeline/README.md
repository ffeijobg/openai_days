# CI Pipeline

A three-stage pipeline that uses an OpenAI model to turn a build script into a GitHub Actions workflow, optimize it, and describe the change as a commit message. A "DevOps Expert" call converts `build.sh` into `main.yml`, a "CI/CD Performance Specialist" call adds dependency caching and saves `main-optimized.yml`, and a "Tech Lead" call summarizes the difference as a one-line conventional commit.

## Details

| Item | Value |
|---|---|
| Script | `ci_pipeline.py` |
| Model | `gpt-5.6-luna` |
| Project directory | `/root/openaiproject` |

### Functions

| Function | Parameters | Returns | max_tokens | temperature |
|---|---|---|---|---|
| `generate_workflow` | `script_content: str` | The workflow YAML as a string | `1500` | `0.0` |
| `optimize_workflow` | `base_yaml_content: str` | The optimized YAML as a string | `1500` | `0.2` |
| `generate_commit` | `original_yaml: str`, `optimized_yaml: str` | A one-line commit message | `100` | `0.2` |

- **`generate_workflow`** sends the build script as the user message. If `script_content` is empty, it reads `/root/openaiproject/build.sh` itself. The system prompt is "You are a DevOps Expert" and asks for a complete, valid GitHub Actions workflow with raw YAML only. It saves the result to `/root/openaiproject/main.yml` and returns it.
- **`optimize_workflow`** sends the YAML from the first call as the user message. The system prompt is "You are a CI/CD Performance Specialist" and asks for an `actions/cache` step before the `pip install` step, with everything else left intact. It saves the result to `/root/openaiproject/main-optimized.yml` and returns it.
- **`generate_commit`** sends both YAML strings, labeled `ORIGINAL YAML` and `OPTIMIZED YAML`. The system prompt is "You are a Tech Lead" and asks for a single-line conventional commit message such as `ci: add caching for dependencies`. Only the first line of the reply is returned.

Both YAML functions strip Markdown code fences if the model adds them despite the instructions. The output is not parsed or validated as YAML.

## Pipeline

```
build.sh -> generate_workflow -> main.yml
                |
                v
         optimize_workflow -> main-optimized.yml
                |
                v
         generate_commit -> printed commit message
```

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

Put `build.sh` in `/root/openaiproject`, then run:

```bash
cd /root/openaiproject
python ci_pipeline.py
```

The script reads `build.sh`, writes `main.yml` and `main-optimized.yml` to `/root/openaiproject`, then prints the commit message. The paths are absolute, so the script can run from any directory, but `/root/openaiproject/build.sh` must exist.

## Example

`build.sh`:

```bash
#!/bin/bash
set -e # Exit immediately if a command exits with a non-zero status.

echo "--- INSTALLING DEPENDENCIES ---"
pip install -r requirements.txt

echo "--- RUNNING TESTS ---"
pytest

echo "--- BUILDING DOCKER IMAGE ---"
docker build -t my-app:latest .
```

The optimized workflow adds this step before `Install dependencies`:

```yaml
- name: Cache pip dependencies
  uses: actions/cache@v4
  with:
    path: ~/.cache/pip
    key: ${{ runner.os }}-pip-${{ hashFiles('requirements.txt') }}
    restore-keys: |
      ${{ runner.os }}-pip-
```

Expected output:

```
ci: add explicit pip dependency caching
```

## Notes

- The model may already enable caching in the base workflow, for example `cache: pip` on `actions/setup-python`. In that case the added `actions/cache` step caches the same directory a second time.
- The generated commit message wording varies between runs.
