# SIEM Detection Engineering, Alert Triage & SOC Operations

![Project cover](presentation/cover.png)

A hands-on **Security Operations Center (SOC)** project that designs, builds and operates a
SIEM-driven SOC for a medium-sized organization — from log onboarding, through detection
engineering and alert triage, to threat intelligence, SOAR automation and AI-assisted triage.

Built as **Project 4** of the **DEPI** (Digital Egypt Pioneers Initiative) cybersecurity track.

| | |
|---|---|
| **Author** | Khalid Eid Hassan Ahmed — ID 2313076 ([khalid-sketch](https://github.com/khalid-sketch)) |
| **SIEM** | Wazuh 4.x (Manager + Indexer + Dashboard) on OpenSearch, ECS-aligned fields |
| **Automation** | Shuffle (SOAR) · TheHive (case management) · MISP (threat intel) |
| **AI** | Ollama running `llama3.1:8b` locally |
| **Presentation** | [`presentation/SIEM_SOC_Project4_Presentation.pdf`](presentation/SIEM_SOC_Project4_Presentation.pdf) (21 slides) |

> ℹ️ **Lab scenario:** the organization (*NileTech Solutions*), metrics, IPs, domains and hashes
> are simulated for a lab environment. IPs use RFC 5737 documentation ranges and IOCs are defanged.

---

## Scenario & Lab

**NileTech Solutions** (fictional): 450 employees, 2 sites, hybrid Microsoft 365 / on-prem
Active Directory, ~520 endpoints, 60 servers and AWS workloads (≈580 monitored assets).

**Lab:** single-node Wazuh VM · 6 agents (Windows 10/11, Windows Server 2019 DC, Ubuntu web
server) · pfSense firewall syslog · Kali attacker VM · Ollama on the analyst workstation.

---

## Repository Structure

```
├── presentation/                    # 21-slide PDF + preview images
├── week1-siem-architecture/
│   ├── architecture.md              # SIEM architecture diagram (Mermaid) + sizing
│   ├── data-source-inventory.md     # 13 log sources, EPS, priority
│   ├── field-mapping.md             # raw → ECS normalized fields
│   ├── retention-plan.md            # hot / warm / cold / archive tiers
│   ├── log-onboarding.md            # onboarding evidence & checklist
│   └── configs/                     # Wazuh agent / manager / AWS configs
├── week2-detection-rules/
│   ├── use-cases.md                 # detection use-case document (UC-01 … UC-08)
│   ├── rule-logic.md                # pseudocode + Splunk/OpenSearch equivalents
│   ├── tuning-and-test-results.md   # FP/FN tuning notes & test results
│   └── rules/local_rules.xml        # Wazuh correlation rules
├── week3-dashboards-triage/
│   ├── kpi-definitions.md           # MTTD, MTTR, closure rate, …
│   ├── soc-dashboard.md             # dashboard panels & lab results
│   ├── triage-workflow.md           # structured triage process & priority matrix
│   ├── triage-reports/              # 3 alert triage reports
│   └── escalation-communication.md  # escalation email + matrix + TI enrichment
└── week4-threat-intel-soar-ai/
    ├── threat-intel-enrichment.md   # IOC integration & enrichment report
    ├── mitre-coverage.md            # ATT&CK coverage map
    ├── soar-phishing-playbook.md    # SOAR playbook (Mermaid flow)
    ├── ai-triage/                   # Ollama-assisted triage script + prompts
    └── final-soc-operations-report.md
```

---

## Week-by-Week Deliverables

### Week 1 — SIEM Architecture & Log Onboarding
| Deliverable | Link |
|---|---|
| SIEM architecture diagram | [architecture.md](week1-siem-architecture/architecture.md) |
| Data source inventory | [data-source-inventory.md](week1-siem-architecture/data-source-inventory.md) |
| Log onboarding evidence | [log-onboarding.md](week1-siem-architecture/log-onboarding.md) · [configs/](week1-siem-architecture/configs) |
| Normalized field mapping | [field-mapping.md](week1-siem-architecture/field-mapping.md) |
| Retention plan | [retention-plan.md](week1-siem-architecture/retention-plan.md) |

![Architecture](presentation/architecture.png)

### Week 2 — Correlation Rules & Detection Use Cases
| Deliverable | Link |
|---|---|
| Detection use-case document | [use-cases.md](week2-detection-rules/use-cases.md) |
| 8 correlation rules (+UC-01b) | [rules/local_rules.xml](week2-detection-rules/rules/local_rules.xml) |
| Rule logic / pseudocode | [rule-logic.md](week2-detection-rules/rule-logic.md) |
| Tuning notes & test results | [tuning-and-test-results.md](week2-detection-rules/tuning-and-test-results.md) |

| ID | Detection | Logic | ATT&CK | Severity |
|---|---|---|---|---|
| UC-01 | Brute force — many failed logons from one source | Threshold | T1110.001 | High |
| UC-02 | Brute force followed by successful login | Sequence | T1110 → T1078 | Critical |
| UC-03 | Impossible travel / new-country login | Behavioral | T1078.004 | High |
| UC-04 | Lateral movement — one account to ≥3 hosts / PsExec | Threshold + sequence | T1021.002, T1570 | Critical |
| UC-05 | Persistence — new service / scheduled task / Run key | Rule match + allow-list | T1543.003, T1053.005, T1547.001 | High |
| UC-06 | Data exfiltration — outbound volume anomaly | Behavioral baseline | T1048, T1041 | Critical |
| UC-07 | Account added to privileged group | Rule match | T1098 | High |
| UC-08 | Encoded / obfuscated PowerShell | Rule match + regex | T1059.001, T1027 | High |

### Week 3 — Dashboards, Metrics & Alert Triage
| Deliverable | Link |
|---|---|
| KPI definitions | [kpi-definitions.md](week3-dashboards-triage/kpi-definitions.md) |
| SOC dashboard | [soc-dashboard.md](week3-dashboards-triage/soc-dashboard.md) |
| Triage reports (3 alerts) | [triage-reports/](week3-dashboards-triage/triage-reports) |
| Escalation communication & TI enrichment | [escalation-communication.md](week3-dashboards-triage/escalation-communication.md) |

![SOC dashboard](presentation/soc-dashboard.png)

### Week 4 — Threat Intel, SOAR & AI-Assisted SOC
| Deliverable | Link |
|---|---|
| Threat intel enrichment report | [threat-intel-enrichment.md](week4-threat-intel-soar-ai/threat-intel-enrichment.md) |
| MITRE ATT&CK coverage map | [mitre-coverage.md](week4-threat-intel-soar-ai/mitre-coverage.md) |
| SOAR playbook (phishing) | [soar-phishing-playbook.md](week4-threat-intel-soar-ai/soar-phishing-playbook.md) |
| AI-assisted triage workflow | [ai-triage/](week4-threat-intel-soar-ai/ai-triage) |
| Final SOC operations report | [final-soc-operations-report.md](week4-threat-intel-soar-ai/final-soc-operations-report.md) |

![MITRE coverage](presentation/mitre-coverage.png)

---

## Results (lab, baseline → after project)

| Metric | Week 1 | Week 4 | Change |
|---|---|---|---|
| Log sources onboarded | 3 | 13 | +10 |
| False positives / week | 122 | 16 | −87% |
| MTTD | 32 min | 12 min | −63% |
| MTTR (P1/P2) | 7.9 h | 2.6 h | −67% |
| Phishing handling time | 35 min | 4 min | −89% |
| ATT&CK priority coverage | ~15% | 55% full (87% incl. partial) | +40 pts |
| Closure rate within SLA | 71% | 93% | +22 pts |

## Key Takeaways

- Detection quality depends more on **clean, normalized data** and **disciplined tuning** than on the number of rules.
- Every exclusion is documented, approved and re-tested so tuning never hides real attacks (the low-and-slow brute-force false negative led to UC-01b).
- SOAR removes repetitive work; a **local** LLM speeds up documentation, but the analyst always verifies.

---

*Part of SOC / detection-engineering training under the DEPI program.*
