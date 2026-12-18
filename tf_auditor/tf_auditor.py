from openai import OpenAI
import json
import os


client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def security_scan(tf_content: str) -> str:
    """Ask the model (as a Security Linter) to scan the Terraform content and
    return the identified security issues."""
    system_prompt = (
        "You are a Security Linter. Scan the following Terraform content and "
        "identify security issues, such as open SSH ports (0.0.0.0/0) or missing "
        "encryption. Return a concise bulleted list of the issues found, naming "
        "the affected resource for each. Respond with the list only."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": tf_content},
        ],
        max_tokens=1000,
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

def cost_scan(tf_content: str) -> str:
    """Ask the model (as a FinOps Analyst) to scan the Terraform content for
    expensive resources and suggest cheaper, equivalent alternatives."""
    system_prompt = (
        "You are a FinOps Analyst. Scan the following Terraform content and "
        "identify expensive resources (e.g., m5.2xlarge). For each one, suggest "
        "a cheaper, equivalent alternative (like t3.micro). Return a concise "
        "bulleted list naming the affected resource, its current setting, and "
        "the suggested replacement. Respond with the list only."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": tf_content},
        ],
        max_tokens=1000,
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

def apply_fixes(tf_content: str, sec_issues: str, cost_issues: str) -> str:
    """Ask the model (as a Senior SRE) to rewrite the entire main.tf, addressing
    all identified issues, save it as fixed_main.tf, and return the content."""
    project_dir = "/root/openaiproject"
    output_path = os.path.join(project_dir, "fixed_main.tf")

    system_prompt = (
        "You are a Senior SRE. You are given an original Terraform file and two "
        "reports: security issues and cost issues. Rewrite the entire main.tf "
        "file, addressing all identified issues. Respond ONLY with the complete "
        "raw Terraform code, with no explanations and no Markdown fences "
        "(```hcl)."
    )
    user_prompt = (
        f"ORIGINAL main.tf:\n{tf_content}\n\n"
        f"SECURITY REPORT:\n{sec_issues}\n\n"
        f"COST REPORT:\n{cost_issues}"
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        max_tokens=3000,
        temperature=0.0,
    )
    fixed = response.choices[0].message.content.strip()

    # Strip Markdown fences if the model adds them despite instructions
    if fixed.startswith("```"):
        lines = fixed.splitlines()[1:]
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        fixed = "\n".join(lines).strip()

    os.makedirs(project_dir, exist_ok=True)
    with open(output_path, "w") as f:
        f.write(fixed)
    return fixed


if __name__ == "__main__":
    # Read the original Terraform file
    with open("main.tf", "r") as f:
        tf_content = f.read()

    # Run both scans
    sec_issues = security_scan(tf_content=tf_content)
    cost_issues = cost_scan(tf_content=tf_content)

    # Apply fixes using both reports -> saves fixed_main.tf
    fixed_tf = apply_fixes(
        tf_content=tf_content,
        sec_issues=sec_issues,
        cost_issues=cost_issues,
    )

    if fixed_tf and os.path.exists("/root/openaiproject/fixed_main.tf"):
        print("Success: fixed Terraform file generated at /root/openaiproject/fixed_main.tf")
    else:
        print("Error: fixed Terraform file was not generated.")