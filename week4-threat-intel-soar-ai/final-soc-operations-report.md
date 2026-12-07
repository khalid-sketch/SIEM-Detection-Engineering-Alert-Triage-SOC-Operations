# Final SOC Operations Report

**Project:** SIEM Detection Engineering, Alert Triage & SOC Operations (DEPI Project 4)
**Author:** Khalid Eid Hassan Ahmed — ID 2313076
**Environment:** Wazuh 4.x lab · Shuffle · TheHive · MISP · Ollama

## 1. Executive summary
Over four weeks a SIEM-driven SOC was designed and operated for a simulated medium-sized
organization (NileTech Solutions, ≈580 assets). Thirteen log sources were onboarded and
normalized, eight correlation use cases were written, tested and tuned, SOC KPIs were defined
and tracked on a dashboard, and threat intelligence, a SOAR phishing playbook and local
AI-assisted triage were added.

## 2. Results (baseline → after project)

| Metric | Week 1 | Week 4 | Change |
|---|---|---|---|
| Log sources onboarded | 3 | 13 | +10 |
| Tested correlation rules | 0 | 8 (+UC-01b) | +9 |
| False positives / week | 122 | 16 | −87 % |
| MTTD | 32 min | 12 min | −63 % |
| MTTR (P1/P2) | 7.9 h | 2.6 h | −67 % |
| Phishing handling time | 35 min | 4 min | −89 % |
| ATT&CK priority coverage | ~15 % | 55 % (87 % incl. partial) | +40 pts |
| Closure rate within SLA | 71 % | 93 % | +22 pts |

## 3. Deliverables completed
- **Week 1:** architecture, data source inventory, onboarding evidence, field mapping, retention plan ✔
- **Week 2:** use-case document, 8 rules, logic/pseudocode, tuning notes, test results ✔
- **Week 3:** KPI definitions, dashboard, 3 triage reports, escalation communication, TI enrichment ✔
- **Week 4:** TI enrichment report, MITRE coverage map, SOAR playbook, AI-assisted workflow ✔

## 4. Notable incidents handled
| Case | Detection | Verdict | Outcome |
|---|---|---|---|
| INC-2026-0147 | UC-02 brute force → VPN success | TP, P1 | Account contained in 17 min; MFA number matching enforced |
| INC-2026-0151 | UC-08 encoded PowerShell | TP, P2 | Phishing campaign to 7 users contained; host re-imaged |
| INC-2026-0153 | UC-06 outbound volume | FP, P3 | Backup traffic; rule tuned, still detects exfil test |

## 5. Lessons learned
- Detection quality depends more on clean, normalized data and disciplined tuning than on the number of rules.
- Tuning must be narrow and re-tested; testing revealed a false negative (low-and-slow brute force).
- Automation (SOAR) removes repetitive work; local LLMs help with documentation but can hallucinate.

## 6. Recommendations (next 90 days)
1. Close ATT&CK gaps: LSASS access (T1003), EDR tampering (T1562), DNS tunneling (T1572), shadow-copy deletion (T1490).
2. Move the lab design to an HA production cluster and deploy Sysmon to all servers.
3. Enforce MFA number matching and conditional access for all users.
4. Run monthly purple-team exercises with Atomic Red Team.
5. Extend SOAR to malware and account-compromise playbooks.
