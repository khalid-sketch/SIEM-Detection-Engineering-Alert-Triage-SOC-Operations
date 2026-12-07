# AI-Assisted Triage Workflow (Ollama, local LLM)

```mermaid
flowchart LR
  A[Wazuh alert JSON] --> B[triage_assist.py<br/>masks usernames / PII]
  B --> C[Ollama llama3.1:8b<br/>localhost:11434]
  C --> D[Summary · ATT&CK mapping<br/>investigation questions · severity]
  D --> E[Analyst validates]
  E --> F[Saved to TheHive case<br/>labelled AI-draft]
```

## Use cases
- Alert summarization (avg ≈ 9 s per alert on the lab workstation)
- Investigation-prompt generation
- Decoding / explaining command lines
- Drafting triage and escalation reports

## Guardrails
- Runs 100 % locally — no alert data leaves the network.
- Usernames and emails are masked before being sent to the model.
- The LLM advises, the analyst decides; outputs are labelled **AI-draft**.
- Prompt templates are version-controlled in [`prompts/`](prompts).

## Usage
```bash
ollama pull llama3.1:8b
pip install requests
python triage_assist.py sample_alert_100170.json            # summary + questions
python triage_assist.py sample_alert_100170.json --report   # draft triage report
```

## Results (25 lab alerts)
- Triage documentation time: 18 → 7 min per alert (−61 %).
- Hallucinated details caught in 2 of 25 tests → analyst verification is mandatory.

Sample output: [sample-output.md](sample-output.md)
