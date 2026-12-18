from openai import OpenAI
import os


client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def generate_code(requirements_path: str, output_path: str) -> str:
    with open(requirements_path, "r") as f:
        requirements = f.read()

    prompt = f"""Based on these requirements, write a Python script that scrapes all <h2> headlines from 'example.com' and prints them. Include imports and a main execution block. Respond ONLY with the raw Python code.

<requirements>
{requirements}
</requirements>"""

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1024,
        temperature=0.0,
    )
    code = response.choices[0].message.content.strip()

    with open(output_path, "w") as f:
        f.write(code)
    return code

def review_code(code_path: str) -> str:
    with open(code_path, "r") as f:
        code = f.read()

    system_prompt = (
        "You are a senior security architect. Review the attached Python code for any "
        "security or best-practice vulnerabilities (e.g., missing 'User-Agent' headers, "
        "no error handling for HTTP 4xx/5xx requests). Output a JSON object with a single "
        "key 'findings', which is a list of strings, each string describing one "
        "vulnerability. If no issues, return an empty list. "
        "Return ONLY the raw JSON, with no Markdown fences or any other text."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": code},
        ],
        max_tokens=1024,
        temperature=0.5,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    generate_code("requirements.txt", "web_scraper.py")

    result = review_code("web_scraper.py")
    print(result)
