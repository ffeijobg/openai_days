import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def summarize(text: str) -> str:
    prompt = (
        "As a professional writer, summarize the following paragraph into a "
        "single-line summary. Return only that one line.\n\n"
        f"Paragraph:\n{text}"
    )
    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1024,
        temperature=0.5,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    paragraph = (
        "Artificial Intelligence enables machines to mimic human intelligence, "
        "performing tasks such as learning, problem-solving, and decision-making "
        "with increasing accuracy."
    )
    response = summarize(paragraph)
    print(response)
