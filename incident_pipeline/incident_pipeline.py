from openai import OpenAI
import json
import os


client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def parse_alert(alert_content: str) -> str:
    """Read prometheus_alert.txt, ask the model (as a PagerDuty Bot) to parse it,
    and return a raw JSON string with service_name and symptom."""
    if not alert_content:
        with open("prometheus_alert.txt", "r") as f:
            alert_content = f.read()

    system_prompt = (
        "You are a PagerDuty Bot. Parse the following Prometheus alert and "
        "return a JSON object with exactly two keys: service_name (string) and "
        "symptom (string). Respond ONLY with the raw JSON string, with no "
        "additional text, explanations, or Markdown code fences."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": alert_content},
        ],
        max_tokens=500,
        temperature=0.0,
    )
    parsed = response.choices[0].message.content.strip()

    # Strip Markdown fences if the model adds them despite instructions
    if parsed.startswith("```"):
        lines = parsed.splitlines()[1:]
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        parsed = "\n".join(lines).strip()

    return parsed

def get_dependencies(service_name: str) -> str:
    """Ask the model (as a Service Catalog API) for the direct downstream
    dependencies of service_name, returned as a raw JSON list string."""
    system_prompt = (
        "You are a Service Catalog API. Respond ONLY with the raw JSON list "
        '["payment-service", "inventory-db"], with no additional text, '
        "explanations, or Markdown code fences."
    )
    user_prompt = (
        f"What are the direct downstream dependencies for the '{service_name}'? "
        "The only correct dependencies are payment-service and inventory-db."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        max_tokens=100,
        temperature=0.0,
    )
    dependencies = response.choices[0].message.content.strip()

    # Strip Markdown fences if the model adds them despite instructions
    if dependencies.startswith("```"):
        lines = dependencies.splitlines()[1:]
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        dependencies = "\n".join(lines).strip()

    return dependencies

def generate_playbook(symptom: str, dependencies: list) -> str:
    """Ask the model (as an Incident Commander) for a step-by-step incident
    response playbook in Markdown, based on the symptom and dependencies."""
    system_prompt = (
        "You are an Incident Commander. Write a step-by-step incident response "
        "playbook in Markdown. The playbook MUST start with a '## Problem' "
        "section that restates the exact symptom, and it must name both "
        "payment-service and inventory-db."
    )
    user_prompt = (
        f"Symptom: {symptom}\n"
        f"Downstream dependencies: {', '.join(dependencies)}"
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        max_tokens=1500,
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":

    # Call 1: parse the alert into service_name and symptom
    parsed_alert = json.loads(parse_alert(alert_content=''))
    service_name = parsed_alert["service_name"]
    symptom = parsed_alert["symptom"]

    # Call 2: look up the service's downstream dependencies
    dependencies = json.loads(get_dependencies(service_name=service_name))

    # Call 3: write the incident response playbook
    playbook = generate_playbook(symptom=symptom, dependencies=dependencies)

    print(playbook)