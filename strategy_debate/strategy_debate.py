from openai import OpenAI
import os


client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE"),
)


def get_cmo_args(problem: str) -> str:
    """Generates the CMO's (pro–e-commerce)  arguments."""
    system_prompt = (
        "You are a Chief Marketing Officer. You are ambitious and focused on "
        "growth. Argue for the e-commerce platform in three concise bullet points."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": problem},
        ],
        max_tokens=1024,
        temperature=0.5,
    )
    cmo_args = response.choices[0].message.content.strip()
    return cmo_args

def get_cfo_args(problem: str) -> str:
    """Generates the CFO's (pro–physical stores) arguments."""
    system_prompt = (
        "You are a Chief Financial Officer. You are cautious and risk-averse. "
        "Argue for modernizing the physical stores in three concise bullet points."
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": problem},
        ],
        max_tokens=1024,
        temperature=0.5,
    )
    cfo_args = response.choices[0].message.content.strip()
    return cfo_args

def get_ceo_decision(problem: str, cmo_args: str, cfo_args: str) -> str:
    """Synthesizes arguments from both sides and produces the CEO's final decision."""
    system_prompt = (
        "You are the CEO. Review the business problem and the conflicting advice "
        "from your CMO and CFO. Make a final decision and write a one-paragraph "
        "executive summary explaining your reasoning and the chosen path."
    )
    user_prompt = (
        f"--- Business problem ---\n{problem}\n\n"
        f"--- CMO's arguments (pro e-commerce) ---\n{cmo_args}\n\n"
        f"--- CFO's arguments (pro physical stores) ---\n{cfo_args}"
    )

    response = client.chat.completions.create(
        model="gpt-5.6-luna",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        max_tokens=1024,
        temperature=0.7,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    business_problem_file = "business_problem.txt"
    with open(business_problem_file, "r") as f:
        business_problem = f.read().strip()

    cmo_review = get_cmo_args(problem=business_problem)
    cfo_review = get_cfo_args(problem=business_problem)
    ceo_decision = get_ceo_decision(problem=business_problem, cmo_args=cmo_review, cfo_args=cfo_review)

    print(ceo_decision)