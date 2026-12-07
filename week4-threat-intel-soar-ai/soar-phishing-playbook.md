# SOAR Playbook — Phishing Response (Shuffle + TheHive)

```mermaid
flowchart TD
  T[Trigger<br/>Report Phishing button · email-gateway alert · UC-08] --> I[Ingest<br/>Shuffle webhook creates TheHive case<br/>parse headers, URLs, attachments]
  I --> E[Enrich<br/>VirusTotal · URLhaus · AbuseIPDB · MISP<br/>sandbox detonation]
  E --> D{Risk score}
  D -- "≥ 70 malicious" --> M1[Block sender & domain at gateway]
  M1 --> M2[Purge message from all mailboxes - M365 Graph]
  M2 --> M3[Block URL / hash on proxy & EDR]
  M3 --> M4[Find clickers in proxy logs<br/>reset creds, revoke sessions]
  M4 --> M5{Payload executed?}
  M5 -- yes --> M6[Isolate host - Wazuh Active Response<br/>analyst approval required]
  M5 -- no --> C
  M6 --> C
  D -- "30–69 review" --> R[L1 analyst review<br/>SPF/DKIM/DMARC, look-alike domain<br/>+ LLM summary]
  R --> D
  D -- "< 30 benign" --> B[Auto-reply to reporter<br/>tag benign]
  B --> C[Close-out<br/>notify user · lessons learned · push IOCs to MISP]
```

## Steps

| # | Step | Automation | Owner |
|---|---|---|---|
| 1 | Trigger | Webhook from mailbox / Wazuh alert | Automatic |
| 2 | Ingest | Create TheHive case, extract observables | Automatic |
| 3 | Enrich | VT, URLhaus, AbuseIPDB, MISP, sandbox | Automatic |
| 4 | Decide | Score ≥ 70 malicious · 30–69 review · < 30 benign | Automatic + L1 for review band |
| 5 | Contain | Block, purge, reset, isolate | Automatic; isolation needs analyst approval |
| 6 | Close-out | Notify user, lessons learned, update IOCs | L1 |

## Risk score
| Signal | Points |
|---|---|
| URL/attachment malicious in VT (≥ 5 engines) | +40 |
| Domain age < 30 days | +15 |
| SPF/DKIM/DMARC fail | +15 |
| Sender look-alike of internal domain | +15 |
| IOC in MISP | +30 |
| Sandbox: process creation / network callback | +30 |

## Results (lab)
| Metric | Manual | With playbook |
|---|---|---|
| Handling time per reported email | 35 min | 4 min |

## Shuffle workflow outline
```yaml
workflow: phishing-response
trigger: webhook /phishing
actions:
  - thehive.create_case: {title: "Phishing - {{subject}}", severity: 2}
  - email.parse: {extract: [urls, attachments, headers]}
  - virustotal.lookup: "{{urls}} {{attachment_hashes}}"
  - urlhaus.lookup: "{{urls}}"
  - misp.search: "{{observables}}"
  - calc.risk_score
  - condition: score >= 70
    then: [gateway.block_sender, graph.purge_message, proxy.block_url, edr.block_hash,
           proxy.search_clickers, ad.reset_password, wazuh.active_response(isolate, approval=true)]
  - condition: score < 30
    then: [email.reply_reporter, thehive.close_case(benign)]
```
