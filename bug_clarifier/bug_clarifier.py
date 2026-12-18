import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def clarify_bug(description: str) -> str:
    prompt = (
        "Rewrite the following raw bug report as a clear, concise bug summary "
        "that a developer can act on. Include the observed behavior, the "
        "trigger, and any missing details worth asking the reporter.\n\n"
        f"Bug report: {description}"
    )
    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=200,
        temperature=0.0,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    bug_report = "App keeps crashing when I click save."
    response = clarify_bug(bug_report)
    print(response)
