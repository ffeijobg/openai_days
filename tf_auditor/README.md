# Terraform Auditor

A three-stage pipeline that uses an OpenAI model to audit a Terraform file and fix it. A "Security Linter" call and a "FinOps Analyst" call each scan `main.tf`, then a "Senior SRE" call rewrites the whole file to address both reports and saves it as `fixed_main.tf`.

## Details

| Item | Value |
|---|---|
| Script | `tf_auditor.py` |
| Model | `gpt-5.6-luna` |
| Output directory | `/root/openaiproject` |

### Functions

| Function | Parameters | Returns | max_tokens | temperature |
|---|---|---|---|---|
| `security_scan` | `tf_content: str` | A bulleted list of security issues | `1000` | `0.0` |
| `cost_scan` | `tf_content: str` | A bulleted list of cost issues and cheaper alternatives | `1000` | `0.0` |
| `apply_fixes` | `tf_content: str`, `sec_issues: str`, `cost_issues: str` | The corrected Terraform as a string | `3000` | `0.0` |

- **`security_scan`** sends the Terraform as the user message. The system prompt is "You are a Security Linter" and asks it to identify issues such as open SSH ports (`0.0.0.0/0`) or missing encryption, as a concise list naming the affected resource.
- **`cost_scan`** sends the Terraform as the user message. The system prompt is "You are a FinOps Analyst" and asks it to identify expensive resources (for example `m5.2xlarge`) and suggest cheaper, equivalent alternatives (like `t3.micro`), as a concise list.
- **`apply_fixes`** sends the original Terraform and both reports, labeled `ORIGINAL main.tf`, `SECURITY REPORT` and `COST REPORT`. The system prompt is "You are a Senior SRE" and asks it to rewrite the entire `main.tf`, addressing all identified issues, as raw Terraform with no explanations or Markdown fences. It strips fences if the model adds them anyway, creates `/root/openaiproject` if needed, saves the result as `fixed_main.tf`, and returns it.

The reports are plain bulleted lists, not JSON. The fixed file is not validated, so run `terraform validate` on it before use.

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

Put `main.tf` in the directory you run from (for example `/root/openaiproject`):

```bash
python tf_auditor.py
```

The script reads `main.tf`, runs both scans, writes `/root/openaiproject/fixed_main.tf`, and prints a confirmation. Relative paths are used for the input, so running from another directory raises `FileNotFoundError` unless `main.tf` is there.

## Example

The sample `main.tf` has an `m5.2xlarge` instance and an SSH rule open to `0.0.0.0/0`. Expected output:

```
Success: fixed Terraform file generated at /root/openaiproject/fixed_main.tf
```

In the generated `fixed_main.tf`, the SSH rule is limited to the default VPC CIDR, the instance type is reduced to `t3.small`, and the security group is attached to the instance. Details vary between runs. The model may not add encryption settings unless the scan reports them.
