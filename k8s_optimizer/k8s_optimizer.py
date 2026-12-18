from openai import OpenAI
import os


client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def get_optimized_resources(yaml_content: str, alert_content: str) -> str:
    """Ask the model (as an SRE) for new resources and return the YAML block."""
    system_prompt = "You are an SRE who right-sizes Kubernetes workloads."
    user_prompt = (
        "Read the attached deployment YAML and the Prometheus alert. "
        "The app is throttling. Calculate new resources: "
        "limits.cpu = P99 + 100m, limits.memory = P99 + 50Mi. "
        "requests should match limits. "
        "Respond ONLY with the 4-line resources: YAML block "
        "(cpu/memory for requests/limits) and nothing else.\n\n"
        f"--- Deployment YAML ---\n{yaml_content}\n\n"
        f"--- Prometheus alert ---\n{alert_content}"
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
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

    return yaml_text

def generate_commit_message(original_yaml: str, new_resources: str) -> str:
    """Ask the model (as a Release Manager) for a one-line Git commit message."""
    system_prompt = "You are a Release Manager who writes concise Git commit messages."
    user_prompt = (
        "Here is the original K8s YAML and the proposed new 'resources:' block. "
        "Write a one-line Git commit message that summarizes the change, "
        "mentioning both cpu and memory. "
        "The commit message must start with a conventional commit type "
        "(e.g. 'perf:' or 'perf(nginx):'). "
        "Respond ONLY with the single-line commit message.\n\n"
        f"--- Original YAML ---\n{original_yaml}\n\n"
        f"--- New resources block ---\n{new_resources}"
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        max_tokens=256,
        temperature=0.2,
    )
    message = response.choices[0].message.content.strip()

    # Strip Markdown fences/quotes if the model adds them, keep a single line
    message = message.strip("`").strip().strip('"').strip()
    return message.splitlines()[0].strip() if message else message


if __name__ == "__main__":

    with open("nginx-deployment.yaml", "r") as f:
        deployment_yaml = f.read()
    with open("prometheus-alert.txt", "r") as f:
        alert_text = f.read()

    optimed_yaml = get_optimized_resources(deployment_yaml, alert_text)

    result = generate_commit_message(deployment_yaml, optimed_yaml)

    print(result)
