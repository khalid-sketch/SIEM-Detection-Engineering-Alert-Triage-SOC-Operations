# SIEM, Detection Engineering, Alert Triage & SOC Operations

A hands-on **Security Operations Center (SOC)** project covering the core
blue-team workflow: ingesting logs into a **SIEM**, engineering **detection
rules**, and performing **alert triage** on the resulting alerts.

Built as part of the **DEPI** (Digital Egypt Pioneers Initiative) program.

> 📝 **Status:** Project scaffold in place — detection content, dashboards, and
> triage notes are being added. Replace the placeholder sections below with your
> actual work.

---

## Objective

Simulate day-to-day SOC operations end to end:

1. **Collect & normalize** logs from multiple sources into a SIEM.
2. **Engineer detections** that turn raw events into meaningful alerts.
3. **Triage alerts** — investigate, classify (true/false positive), and
   recommend response — mapping everything to MITRE ATT&CK.

---

## Scope

| Area | What it covers |
|------|----------------|
| **SIEM Setup** | Log sources, ingestion, parsing/normalization |
| **Detection Engineering** | Writing and tuning detection rules/use-cases |
| **Alert Triage** | Investigating alerts, cutting false positives, escalation |
| **SOC Operations** | Playbooks, documentation, and reporting |

---

## Tools & Technologies

- **SIEM:** _e.g. Wazuh / Splunk / Elastic — specify what you used_
- **Detection:** Sigma rules, correlation searches, MITRE ATT&CK mapping
- **Log sources:** _e.g. Windows Event Logs, Sysmon, firewall, web server_
- **Frameworks:** MITRE ATT&CK, Cyber Kill Chain

---

## Project Contents

> As you add material, link it here so reviewers can navigate the project.

- `detections/` — detection rules / use-cases _(add)_
- `dashboards/` — SIEM dashboards & screenshots _(add)_
- `triage/` — alert investigation write-ups _(add)_
- `docs/` — setup notes and playbooks _(add)_

---

## Detection Use-Cases

> For each detection, document: what it catches, the logic/rule, the data source,
> and the ATT&CK technique it maps to.

| # | Detection | Data Source | ATT&CK Technique | Status |
|---|-----------|-------------|------------------|--------|
| 1 | _e.g. Brute-force logon_ | _Windows 4625_ | _T1110_ | _..._ |
| 2 | _..._ | _..._ | _..._ | _..._ |

---

## Alert Triage Examples

> Short case studies: the alert, what you investigated, the verdict (TP/FP), and
> the recommended action.

**Example — _Alert name_**
- **Trigger:** _..._
- **Investigation:** _..._
- **Verdict:** _True / False Positive_
- **Action:** _..._

---

## Key Takeaways

_Summarize what you learned about building detections, reducing alert fatigue,
and running an effective triage workflow._

---

## About

Part of my SOC / detection-engineering training under the DEPI program, focused
on the practical skills behind real security-operations work.

**Author:** [khalid-sketch](https://github.com/khalid-sketch)
