# OpenAI Project

A set of small Python modules that call the OpenAI Chat Completions API with parameterized prompts.

## Modules

| Module | Script | What it does |
|---|---|---|
| [Ansible Pipeline](ansible_pipeline/README.md) | `ansible_pipeline/ansible_pipeline.py` | Generates an Ansible playbook from a task description, then has an ansible-lint persona return the problems it finds as JSON. |
| [Bug Clarifier](bug_clarifier/README.md) | `bug_clarifier/bug_clarifier.py` | Rewrites a vague bug report into a clear, actionable summary. |
| [Travel Guide Chatbot](chatbot/README.md) | `chatbot/chatbot.py` | Role-play chatbot that greets the user as a friendly travel guide and asks where they want to go. |
| [CI Pipeline](ci_pipeline/README.md) | `ci_pipeline/ci_pipeline.py` | Converts a `build.sh` script into a GitHub Actions workflow, adds dependency caching, then writes a one-line conventional commit message for the change. |
| [Code Commenter](commenter/README.md) | `commenter/commenter.py` | Generates a one-line comment or docstring for a code snippet. |
| [Commit Generator](commit_generator/README.md) | `commit_generator/commit_generator.py` | Generates a one-line commit message (`feat`, `fix` or `docs`) from a description of changes. |
| [Bullet Converter](converter/README.md) | `converter/converter.py` | Converts a paragraph into short, meaningful bullet points. |
| [Docker Stack](docker_stack/README.md) | `docker_stack/docker_stack.py` | Generates a `docker-compose.yml` from an application spec, then has a network engineer explain in one paragraph how the web service reaches the db service. |
| [Haiku Generator](haiku_generator/README.md) | `haiku_generator/haiku_generator.py` | Generates a 5-7-5 haiku about a given topic. |
| [Incident Pipeline](incident_pipeline/README.md) | `incident_pipeline/incident_pipeline.py` | Parses a Prometheus alert into a service and symptom, looks up the service's dependencies, then writes a step-by-step incident response playbook in Markdown. |
| [K8s Optimizer](k8s_optimizer/README.md) | `k8s_optimizer/k8s_optimizer.py` | Right-sizes a throttling Kubernetes deployment from a Prometheus alert (P99 + 100m CPU, P99 + 50Mi memory), then writes a one-line conventional commit message for the change. |
| [Log Analyzer](log_analyzer/README.md) | `log_analyzer/log_analyzer.py` | Audits an application log and summarizes its `[CRITICAL]` entries: error type and immediate impact. |
| [Micro Config Builder](micro_config_builder/README.md) | `micro_config_builder/config_builder.py` | Generates a Kubernetes Deployment YAML file for nginx and checks that it is syntactically valid YAML. |
| [PR Pipeline](pr_pipeline/README.md) | `pr_pipeline/pr_pipeline.py` | Turns a product brief into a 150-word press release, then has a skeptical journalist return the three toughest questions as JSON. |
| [Review Pipeline](review_pipeline/README.md) | `review_pipeline/review_pipeline.py` | Generates a Python web scraper from a requirements file, then reviews the code for security and best-practice issues and returns the findings as JSON. |
| [Sentiment Analyzer](sentment_analyzer/README.md) | `sentment_analyzer/sentment_analyzer.py` | Classifies a text as Positive, Negative or Neutral and gives a short reason. |
| [Strategy Debate](strategy_debate/README.md) | `strategy_debate/strategy_debate.py` | Simulates an executive debate: a CMO argues for e-commerce, a CFO argues for modernizing physical stores, and a CEO makes the final decision. |
| [Quiz Generator](structured_quiz/README.md) | `structured_quiz/quiz_generator.py` | Generates one multiple-choice question on a topic, as a JSON array. |
| [Summarizer](summarizer/README.md) | `summarizer/summarizer.py` | Summarizes a paragraph into a single line. |
| [SEO Tag Generator](tag_generator/README.md) | `tag_generator/tag_generator.py` | Generates a short product title and ten SEO keywords in a given tone. |
| [Terraform Auditor](tf_auditor/README.md) | `tf_auditor/tf_auditor.py` | Scans a Terraform file for security and cost issues, then rewrites the whole file to fix them and saves it as `fixed_main.tf`. |
| [Translator](translator/README.md) | `translator/translator.py` | Translates English text into a target language (run for Spanish and French). |

## Setup

Each script reads its credentials from environment variables, normally defined in `/root/.bash_profile`:

- `OPENAI_API_KEY`
- `OPENAI_API_BASE`

Both are passed to the `OpenAI` client. Without `base_url`, the client calls api.openai.com and the lab key is rejected with a 401 error.

```bash
cd /root/openaiproject
python3 -m venv venv
venv/bin/pip install -r requirements.txt
source /root/.bash_profile   # only if the variables are not already set
```

Run any module with the venv's Python, for example:

```bash
cd commenter && ../venv/bin/python commenter.py
```

The Micro Config Builder also needs PyYAML (`venv/bin/pip install pyyaml`). Its script writes to `/root/openaiproject/deployment.yaml` by default.

## Troubleshooting

- `externally-managed-environment`: pip is the system one. Use `venv/bin/pip` by path, or install `python3-venv` and recreate the venv.
- 401 error: `OPENAI_API_BASE` is missing or not passed to the client.
- Error about `max_tokens`: switch to `max_completion_tokens` if the model rejects it.
