import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def convert_to_bullets(text: str) -> str:
    prompt = (
        "Convert the following paragraph into short, meaningful bullet points. "
        "Return only the bulleted list, with no introductory or concluding text.\n\n"
        f"Paragraph:\n{text}"
    )
    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1024,
        temperature=0.1,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    paragraph = (
        "Artificial Intelligence is transforming industries by automating tasks, "
        "improving decision-making, and enabling new innovations across "
        "healthcare, finance, and education."
    )
    response = convert_to_bullets(paragraph)
    print(response)
