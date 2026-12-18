from openai import OpenAI
import os


client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def generate_compose(spec_path: str, output_path: str):
    """Ask the model (as a Docker expert) for a docker-compose.yml and save it."""
    with open(spec_path, "r") as f:
        spec = f.read()

    system_prompt = (
        "You are a Docker expert. Based on this application spec, write a "
        "complete, valid docker-compose.yml. Respond ONLY with the raw YAML, "
        "with no Markdown fences (```yaml)."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": spec},
        ],
        max_tokens=1500,
        temperature=0.0,
    )
    compose = response.choices[0].message.content.strip()

    # Strip Markdown fences if the model adds them despite instructions
    if compose.startswith("```"):
        lines = compose.splitlines()[1:]
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        compose = "\n".join(lines).strip()

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w") as f:
        f.write(compose)
    return compose

def analyze_networking(compose_path: str) -> str:
    """Ask the model (as a network engineer) to explain, in a single paragraph,
    how the web service reaches the db service in the compose file."""
    with open(compose_path, "r") as f:
        compose_content = f.read()

    system_prompt = (
        "You are a network engineer. Read this Docker Compose file. In a single "
        "paragraph, explain how the web service can connect to the db service "
        "(mentioning service discovery names) and why the db port does not need "
        "to be exposed to the host machine. Respond with a single paragraph and "
        "nothing else: no headings, lists, code blocks, or Markdown."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": compose_content},
        ],
        max_tokens=1024,
        temperature=0.5,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":

    generate_compose('app_spec.txt', 'docker-compose.yml')
    result = analyze_networking('docker-compose.yml')

    print(result)