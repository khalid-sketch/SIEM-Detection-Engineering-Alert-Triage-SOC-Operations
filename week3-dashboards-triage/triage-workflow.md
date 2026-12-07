# Structured Alert Triage Workflow

```mermaid
flowchart LR
  A[1 Receive &<br/>acknowledge] --> B[2 Validate<br/>TP / FP?]
  B --> C[3 Enrich<br/>asset, user, TI]
  C --> D[4 Scope &<br/>correlate]
  D --> E[5 Classify &<br/>prioritize]
  E --> F[6 Contain /<br/>escalate]
  F --> G[7 Document &<br/>close]
  B -- false positive --> T[Close + tuning ticket]
```

## Steps

1. **Receive & acknowledge** — take ownership in TheHive; SLA clock starts.
2. **Validate** — read raw event, confirm the rule logic matched real activity.
3. **Enrich** — asset criticality (CMDB), user context (HR/AD), threat intel (VT, AbuseIPDB, OTX, MISP), GeoIP.
4. **Scope & correlate** — other alerts for the same IP/user/host in ±24 h, affected systems.
5. **Classify & prioritize** — TP / FP / benign TP; priority from the matrix below.
6. **Contain / escalate** — containment within L1/L2 authority, escalate per matrix.
7. **Document & close** — triage report, IOCs to MISP, lessons learned, tuning ticket if FP.

## Priority matrix

| Verdict \ asset criticality | Low | High |
|---|---|---|
| Confirmed malicious | P2 | **P1** |
| Suspicious | P3 | P2 |
| Benign / FP | Close | Close + tune |

**SLA:** P1 respond 15 min · P2 1 h · P3 8 h.

Reports: [Alert #1](triage-reports/alert-01-bruteforce-vpn-login.md) ·
[Alert #2](triage-reports/alert-02-encoded-powershell.md) ·
[Alert #3](triage-reports/alert-03-outbound-volume-fp.md)
