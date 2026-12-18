from openai import OpenAI
import os


client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def generate_playbook(task_path: str, output_path: str) -> str:
    """Ask the model (as an Ansible expert) for a playbook and save it."""
    with open(task_path, "r") as f:
        task = f.read()

    system_prompt = (
        "You are an Ansible expert. Based on this task, write a complete, valid "
        "Ansible playbook. Use the apt and service/ufw modules. Respond ONLY with "
        "the raw YAML, with no Markdown fences (```yaml)."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": task},
        ],
        max_tokens=3000,
        temperature=0.0,
    )
    choice = response.choices[0]
    if choice.message.content is None:
        raise RuntimeError(
            f"Model returned no content (finish_reason={choice.finish_reason}); "
            "increase max_tokens."
        )
    playbook = choice.message.content.strip()

    # Strip Markdown fences if the model adds them despite instructions
    if playbook.startswith("```"):
        lines = playbook.splitlines()[1:]
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        playbook = "\n".join(lines).strip()

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w") as f:
        f.write(playbook)
    return playbook

def lint_playbook(playbook_path: str) -> str:
    """Ask the model (as ansible-lint) to review the playbook and return JSON."""
    with open(playbook_path, "r") as f:
        playbook = f.read()

    system_prompt = (
        "You are ansible-lint. Review this playbook. Check for: "
        "1) Missing name on any tasks. "
        "2) Missing become: yes for privileged tasks (like apt or service). "
        "3) Using state: latest for packages. "
        "Return a JSON object with a single key lint_errors, which is a list of "
        "strings. If there are no issues, return {\"lint_errors\": []}. "
        "Respond ONLY with the raw JSON."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": playbook},
        ],
        max_tokens=1024,
        temperature=0.1,
    )
    choice = response.choices[0]
    if choice.message.content is None:
        raise RuntimeError(
            f"Model returned no content (finish_reason={choice.finish_reason}); "
            "increase max_tokens."
        )
    return choice.message.content.strip()


if __name__ == "__main__":

    generate_playbook('task.txt', 'playbook.yaml')

    result = lint_playbook('playbook.yaml')

    print(result)
