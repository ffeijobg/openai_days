import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def translate_to_language(text: str, language: str) -> str:
    prompt = (
        f"As a professional translator, translate the following English text into {language}. "
        "Return only the translation.\n\n"
        f"Text:\n{text}"
    )
    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1024,
        temperature=0.7,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    text = "Good morning, how are you?"
    for language in ("Spanish", "French"):
        response = translate_to_language(text, language)
        print(f"{language}: {response}")
