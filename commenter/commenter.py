import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def generate_comment(code_snippet: str) -> str:
    prompt = (
        "Write a clear, one-line comment or docstring explaining what the "
        "following code does. Return ONLY the comment, with no markdown "
        "code blocks or extra text.\n\n"
        f"Code:\n{code_snippet}"
    )
    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1024,
        temperature=0.2,
    )
    comment = response.choices[0].message.content.strip()
    print(comment)
    return comment


if __name__ == "__main__":
    snippet = """def calculate_area(length, width):
    return length * width
"""
    response = generate_comment(snippet)
