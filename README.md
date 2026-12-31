# Palo Alto Firewall AI Agent V13
## Generative AI Security Analyst with Guardrails

Standalone read-only prototype for aggregate analysis of normalized firewall drift findings. Offline deterministic mode is default. Optional OpenAI Responses API mode receives only four aggregate counts, not raw firewall rules or names.

```text
Findings JSON -> Validation -> Aggregate counts -> Optional LLM
                                         -> Output gate
                                         -> Advisory JSON -> Human review
```

## Run
```bash
python analyst.py sample_findings.json
python -m unittest discover -s tests -v
```
Optional external mode (requires approved data sharing, credentials and model access):
```bash
pip install -r requirements.txt
export OPENAI_API_KEY="..."
export OPENAI_MODEL="YOUR_APPROVED_MODEL_ID"
export ALLOW_EXTERNAL_LLM=yes
python analyst.py sample_findings.json --llm
```
PowerShell: `$env:ALLOW_EXTERNAL_LLM="yes"` and corresponding environment variables.

Input: `{"findings":[{"type":"changed"}]}`; types added, removed, changed, unknown. The output gate is heuristic and can miss unsafe or inaccurate output; LLM summaries are unverified. External requests may incur costs and data handling depends on provider settings. Review provider policies before use. No live firewall, tools, raw policy transmission, authentication, remediation, or integration with V12. No compliance verdict. No live API test performed. Not production-ready.
