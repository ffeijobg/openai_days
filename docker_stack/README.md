# Docker Stack

A two-stage pipeline that uses an OpenAI model to build and explain a Docker Compose stack. A "Docker expert" call turns an application spec into a `docker-compose.yml`, then a "network engineer" call reads that file and explains in one paragraph how the `web` service reaches the `db` service.

## Details

| Item | Value |
|---|---|
| Script | `docker_stack.py` |
| Model | `gpt-5.6-luna` |

### Functions

| Function | Parameters | Returns | max_tokens | temperature |
|---|---|---|---|---|
| `generate_compose` | `spec_path: str`, `output_path: str` | The compose YAML as a string | `1500` | `0.0` |
| `analyze_networking` | `compose_path: str` | A single paragraph as a string | `1024` | `0.5` |

- **`generate_compose`** reads the application spec from `spec_path` and sends it as the user message. The system prompt is "You are a Docker expert" and asks for a complete, valid `docker-compose.yml` as raw YAML with no Markdown fences. It strips fences if the model adds them anyway, creates the parent directory of `output_path` if needed, saves the file there, and returns it.
- **`analyze_networking`** reads the whole compose file from `compose_path` and sends it as the user message. The system prompt is "You are a network engineer" and asks for a single paragraph explaining how the `web` service can connect to the `db` service (mentioning service discovery names) and why the `db` port does not need to be exposed to the host machine. The prompt tells the model to respond with that paragraph and nothing else. The function returns the reply as is.

The single-paragraph format is requested in the prompt, not enforced. The generated YAML is not validated.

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

Put `app_spec.txt` in the directory you run from (for example `/root/openaiproject`):

```bash
python docker_stack.py
```

The script reads `app_spec.txt`, writes `docker-compose.yml` in the same directory, then prints the networking paragraph. Relative paths are used, so running from another directory raises `FileNotFoundError` unless the spec is there.

## Example

`app_spec.txt`:

```
I need a full web stack for 'my-app' with three services: a 'web' service (Python/Flask, depends on db and cache), a 'db' service (Postgres, use 'POSTGRES_PASSWORD=supersecret'), and a 'cache' service (Redis).
```

Expected output (wording varies between runs):

```
The web service can connect to the db service over Docker Compose's default network using the service name db as its hostname, as specified in DATABASE_URL (postgresql://postgres:supersecret@db:5432/myapp); Docker's internal DNS resolves db to the database container's IP address, and similarly resolves cache for Redis connections. The db service's PostgreSQL port 5432 does not need to be published to the host because web communicates with it directly over the internal Compose network, while only the web service's port 5000 is exposed for access from the host machine.
```
