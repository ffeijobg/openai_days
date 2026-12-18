from openai import OpenAI
import os


client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def generate_workflow(script_content: str) -> str:
    """Read build.sh, ask the model (as a DevOps expert) to convert it into a
    GitHub Actions workflow, save it as main.yml, and return the YAML."""
    project_dir = "/root/openaiproject"
    build_path = os.path.join(project_dir, "build.sh")
    output_path = os.path.join(project_dir, "main.yml")

    if not script_content:
        with open(build_path, "r") as f:
            script_content = f.read()

    system_prompt = (
        "You are a DevOps Expert. Convert the following build.sh script into a "
        "complete, valid GitHub Actions workflow YAML (main.yml). Respond ONLY "
        "with the raw YAML, with no Markdown fences (```yaml)."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": script_content},
        ],
        max_tokens=1500,
        temperature=0.0,
    )
    workflow = response.choices[0].message.content.strip()

    # Strip Markdown fences if the model adds them despite instructions
    if workflow.startswith("```"):
        lines = workflow.splitlines()[1:]
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        workflow = "\n".join(lines).strip()

    os.makedirs(project_dir, exist_ok=True)
    with open(output_path, "w") as f:
        f.write(workflow)
    return workflow

def optimize_workflow(base_yaml_content: str) -> str:
    """Ask the model (as a CI/CD Performance Specialist) to add an actions/cache
    step before 'pip install', save as main-optimized.yml, and return the YAML."""
    project_dir = "/root/openaiproject"
    output_path = os.path.join(project_dir, "main-optimized.yml")

    system_prompt = (
        "You are a CI/CD Performance Specialist. Take the following GitHub "
        "Actions workflow YAML and add an actions/cache step before the "
        "'pip install' step to cache dependencies. Keep everything else intact. "
        "Respond ONLY with the raw YAML, with no Markdown fences (```yaml)."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": base_yaml_content},
        ],
        max_tokens=1500,
        temperature=0.0,
    )
    optimized = response.choices[0].message.content.strip()

    # Strip Markdown fences if the model adds them despite instructions
    if optimized.startswith("```"):
        lines = optimized.splitlines()[1:]
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        optimized = "\n".join(lines).strip()

    os.makedirs(project_dir, exist_ok=True)
    with open(output_path, "w") as f:
        f.write(optimized)
    return optimized

def generate_commit(original_yaml: str, optimized_yaml: str) -> str:
    """Ask the model (as a Tech Lead) to summarize the change between the two
    YAML files as a single-line conventional commit message."""
    system_prompt = (
        "You are a Tech Lead. Compare the original and optimized GitHub Actions "
        "workflow YAML and summarize the change in a single, one-line "
        "conventional commit message (e.g., ci: add caching for dependencies). "
        "Return ONLY the commit message, with no quotes, Markdown, or explanation."
    )
    user_prompt = (
        f"ORIGINAL YAML:\n{original_yaml}\n\n"
        f"OPTIMIZED YAML:\n{optimized_yaml}"
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        max_tokens=100,
        temperature=0.5,
    )
    message = response.choices[0].message.content.strip()
    # Enforce a single line
    return message.splitlines()[0].strip() if message else message

if __name__ == "__main__":
    project_dir = "/root/openaiproject"

    # Read the input build script
    with open(os.path.join(project_dir, "build.sh"), "r") as f:
        script_content = f.read()

    # Call 1 -> saves main.yml
    original_yaml = generate_workflow(script_content)

    # Call 2 -> saves main-optimized.yml
    optimized_yaml = optimize_workflow(original_yaml)

    # Call 3 -> one-line conventional commit message
    commit_message = generate_commit(original_yaml, optimized_yaml)

    print(commit_message)
