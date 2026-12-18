# Strategy Debate

A three-call pipeline that uses an OpenAI model to simulate an executive debate. A "CMO" argues for the e-commerce platform, a "CFO" argues for modernizing the physical stores, and a "CEO" reviews both sides and makes the final decision.

## Details

| Item | Value |
|---|---|
| Script | `strategy_debate.py` |
| Model | `gpt-5.6-luna` |
| max_tokens | `1500` (all calls) |
| temperature | `0.7` (all calls) |

### Functions

| Function | Parameters | Returns |
|---|---|---|
| `get_cmo_args` | `problem: str` | The CMO's three bullet points (pro e-commerce) |
| `get_cfo_args` | `problem: str` | The CFO's three bullet points (pro physical stores) |
| `get_ceo_decision` | `problem: str`, `cmo_args: str`, `cfo_args: str` | The CEO's final decision as a one-paragraph executive summary |

- **`get_cmo_args`** sends the business problem as the user message. The system prompt is "You are a Chief Marketing Officer. You are ambitious and focused on growth. Argue for the e-commerce platform in three concise bullet points."
- **`get_cfo_args`** sends the same business problem. The system prompt is "You are a Chief Financial Officer. You are cautious and risk-averse. Argue for modernizing the physical stores in three concise bullet points."
- **`get_ceo_decision`** builds one larger user message with three labeled sections: the business problem, the CMO's arguments and the CFO's arguments. The system prompt is "You are the CEO. Review the business problem and the conflicting advice from your CMO and CFO. Make a final decision and write a one-paragraph executive summary explaining your reasoning and the chosen path."

Each function returns the model's reply as a string, stripped of surrounding whitespace. The bullet count and paragraph length are requested in the prompts, not enforced.

## Configuration

The OpenAI client reads two environment variables:

| Variable | Purpose |
|---|---|
| `OPENAI_API_KEY` | API key |
| `OPENAI_API_BASE` | Base URL of the API endpoint |

## Requirements

```bash
pip install openai
```

## Run

Put `business_problem.txt` in the directory you run from. It holds the business problem in plain text, for example a retailer deciding where to invest its budget:

```bash
python strategy_debate.py
```

The script reads the problem, gets the CMO and CFO arguments, passes all three to the CEO, and prints only the CEO's decision. The CMO and CFO bullets are not printed. If `business_problem.txt` is not in the current directory, the script raises `FileNotFoundError`.

## Expected output

A single paragraph from the CEO that picks a path and explains the reasoning, weighing the CMO's growth case against the CFO's risk case.

The exact wording varies by model run.
