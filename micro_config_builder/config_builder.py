from openai import OpenAI
import os
import yaml


client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def generate_yaml(prompt: str, output_path: str):
    """Generate a Kubernetes YAML file from a natural-language prompt and save it."""
    system_prompt = (
        "Generate a valid Kubernetes Deployment YAML file for deployment for nginx. "
        "Respond ONLY with raw YAML."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt},
        ],
        max_tokens=1024,
        temperature=0.2,
    )
    yaml_text = response.choices[0].message.content.strip()

    # Strip Markdown fences if the model adds them despite instructions
    if yaml_text.startswith("```"):
        lines = yaml_text.splitlines()[1:]
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        yaml_text = "\n".join(lines).strip()

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w") as f:
        f.write(yaml_text)
    return yaml_text

def validate_yaml(file_path: str) -> bool:
    """Return True if the file at file_path is syntactically valid YAML."""
    try:
        with open(file_path, "r") as f:
            list(yaml.safe_load_all(f))
    except (OSError, yaml.YAMLError) as e:
        print(f"Invalid YAML in {file_path}: {e}")
        return False
    return True


if __name__ == "__main__":
    instructions = "Generate a valid Kubernetes Deployment YAML file for deployment for nginx. Respond ONLY with raw YAML."
    yaml_path = "/root/openaiproject/deployment.yaml"
    generate_yaml(instructions, yaml_path)

    is_valid = validate_yaml(yaml_path)
    if is_valid:
        print(f"VALID")
    else:
        print(f"INVALID")
