import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def generate_haiku(topic: str) -> str:
    parameterized_prompt = (
        f"Write a haiku about the following topic: {topic}\n"
        "Strictly follow the 5-7-5 syllable structure: five syllables on the "
        "first line, seven on the second, and five on the third. "
        "Return exactly three distinct lines and nothing else."
    )
    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[{"role": "user", "content": parameterized_prompt}],
        max_tokens=1024,
        temperature=0.0,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    topic = "sky"
    response = generate_haiku(topic)
    print(response)
