# Log Analyzer

Audits an application log and summarizes its `[CRITICAL]` entries: the error type and the immediate impact.

## Details

| Item | Value |
|---|---|
| Script | `log_analyzer.py` |
| Function | `analyze_log_anomaly(log_file_path: str) -> str` |
| Parameters | log_file_path |
| Model | `gpt-5.6-luna` |
| max_tokens | `1024` |
| temperature | `0.1` |

## Input

The script reads the entire log file at `/root/openaiproject/app.log` and includes its content in a single user message. To analyze a different file, change `log_path` in the script.

## Run

From the project root, with the virtual environment set up (see the root README):

```bash
cd log_analyzer
../venv/bin/python log_analyzer.py
```

## Expected output

A two-part summary for each `[CRITICAL]` line. Other log levels are ignored.

```
1) Error Type: <the kind of failure>
2) Immediate Impact: <what stops working or is at risk right now>
```

If the log has no `[CRITICAL]` line, the expected reply is `No [CRITICAL] entries found.`

The exact wording varies by model run.
