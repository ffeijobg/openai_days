import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)

prompt = "You are a friendly travel guide. Greet the user and ask where they want to go."

response = client.chat.completions.create(
    model="gpt-5.6-luna",
    messages=[{"role": "user", "content": prompt}],
    max_tokens=1024,
    temperature=0.7,
)

print(response.choices[0].message.content)
