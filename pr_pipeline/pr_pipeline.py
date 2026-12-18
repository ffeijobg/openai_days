from openai import OpenAI
import os


client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def generate_press_release(brief_path: str, output_path: str) -> str:
    """Ask the model (as a PR specialist) for a press release and save it."""
    with open(brief_path, "r") as f:
        brief = f.read()

    system_prompt = (
        "You are a PR specialist. Based on this product brief, write an "
        "exciting, 150-word professional press release."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": brief},
        ],
        max_tokens=1500,
        temperature=0.7,
    )
    press_release = response.choices[0].message.content.strip()

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w") as f:
        f.write(press_release)
    return press_release

def analyze_press_release(pr_path: str) -> str:
    """Ask the model (as a skeptical journalist) for the 3 toughest questions, as JSON."""
    with open(pr_path, "r") as f:
        press_release = f.read()

    system_prompt = (
        "You are a cynical, skeptical tech journalist. Read the following press "
        "release. Identify the 'Top 3 Toughest Questions' a journalist would ask "
        "about this product. Return a JSON object with a single key "
        "tough_questions, which is a list of strings. "
        "Return ONLY the raw JSON object, with no additional text, explanations, "
        "or Markdown code fences."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": press_release},
        ],
        max_tokens=1500,
        temperature=0.5,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":

    generate_press_release('product_brief.txt', 'press_release.txt')

    result = analyze_press_release('press_release.txt')

    print(result)
