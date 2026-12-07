# Triage Report #2 — UC-08 Encoded PowerShell

| Field | Detail |
|---|---|
| **Case** | INC-2026-0151 |
| **Priority / verdict** | **P2 · True Positive** |
| **Alert** | Rule 100170 · WIN11-FIN-07 · user h.salem · 2026-11-19 10:42 UTC |
| **Evidence** | `powershell -w hidden -enc SQBFAFgAIAAo…` spawned by `WINWORD.EXE` → decoded: `IEX` download from `hxxp://invoice-portal[.]top/a.ps1` |
| **Enrichment** | Domain registered 3 days earlier; listed on URLhaus; VirusTotal 14/94; file hash matches an AgentTesla loader (OTX pulse) |
| **Scope** | Same phishing email delivered to 7 users; 1 opened the macro; no outbound beacon after firewall block |
| **Actions** | Host isolated (Wazuh Active Response + EDR), mailbox purge for 7 users, domain & hash blocked, re-image scheduled |
| **Verdict** | Phishing → macro → PowerShell loader |
| **ATT&CK** | T1566.001 Spearphishing Attachment · T1204.002 Malicious File · T1059.001 PowerShell · T1027 Obfuscation |

## Analyst notes
- Parent process `WINWORD.EXE` → `powershell.exe` is a strong malicious indicator.
- Decoded command was obtained with:
  ```bash
  echo 'SQBFAFgAIAAo...' | base64 -d | iconv -f UTF-16LE -t UTF-8
  ```
- The AI-assisted summary (week 4) for this alert is in
  [`../../week4-threat-intel-soar-ai/ai-triage/sample-output.md`](../../week4-threat-intel-soar-ai/ai-triage/sample-output.md).

## Recommendations
- Block Office macros from the internet via GPO.
- Trigger the phishing SOAR playbook automatically for UC-08 alerts whose parent is an Office process.
