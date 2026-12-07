# SOC KPI Definitions

| KPI | Definition | Formula / source | Target |
|---|---|---|---|
| **MTTD** — Mean Time to Detect | Average time between the first malicious event and alert creation | Σ(alert.created − event.first_seen) ÷ # true-positive incidents | < 15 min |
| **MTTA** — Mean Time to Acknowledge | Time until an analyst picks up the alert | Σ(ack_time − alert.created) ÷ # alerts | < 10 min (P1) |
| **MTTR** — Mean Time to Respond/Resolve | Time from detection to containment / closure | Σ(case.closed − alert.created) ÷ # incidents | P1 < 4 h · P2 < 24 h |
| **Alert volume** | Number of alerts by severity per day / week | count(alerts) by rule.level | Downward trend for low-value alerts |
| **Closure rate** | Share of alerts closed within SLA | closed_in_SLA ÷ total alerts × 100 | ≥ 90 % |
| **True-positive rate** | Signal quality of detections | TP ÷ (TP + FP) × 100 | ≥ 30 % |
| **Top attackers** | Source IPs / users generating the most hostile alerts | top 10 source.ip by alert count (level ≥ 10) | Reviewed daily |
| **Top targets** | Most-targeted hosts / accounts | top 10 host.name / user.name | Input to hardening |
| **Detection coverage** | ATT&CK priority techniques with ≥1 tested rule | covered ÷ in-scope techniques | ≥ 60 % of priority list |

## Data sources for the KPIs
- Alert timestamps: `wazuh-alerts-*` index.
- Acknowledge / close timestamps and verdicts (TP/FP): TheHive case API.
- Severity mapping: Wazuh level 3–6 Low, 7–9 Medium, 10–12 High, 13–15 Critical.
