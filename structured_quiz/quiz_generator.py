from openai import OpenAI
import os


client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def generate_quiz(topic: str) -> str:
    system_prompt = """You are a quiz generator that replies with raw JSON only.

Your entire reply must be a JSON array containing exactly one object, in this shape:
[{"question": "...", "options": ["...", "...", "...", "..."], "answer": "..."}]

Rules:
- Use exactly these three keys: question, options, answer
- options is an array of exactly 4 different strings, with no letter or number prefixes
- answer is the text of the correct option, copied character for character from options
- Exactly one option is correct
- Do not add explanations, markdown, backticks or code blocks"""

    prompt = f"""Generate exactly one multiple-choice question on the topic: '{topic}'.

The question should test practical knowledge, have a single unambiguous correct answer and use three plausible but wrong options. Return only the JSON array."""

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt},
        ],
        max_tokens=1024,
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    topic = "Basic Linux Commands"
    print(generate_quiz(topic))
