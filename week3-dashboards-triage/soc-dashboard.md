# SOC Operational Dashboard

Built in **Wazuh Dashboard** (OpenSearch Dashboards) on the `wazuh-alerts-*` index pattern;
KPI panels use case timestamps exported from TheHive. Values below are from the lab simulation week.

![SOC dashboard](../presentation/soc-dashboard.png)

## Panels

| Panel | Visualization | Query / field |
|---|---|---|
| MTTD | Metric | avg(time_to_detect) on TP cases |
| MTTR (P1/P2) | Metric | avg(case.closed − alert.created) |
| Alert volume by severity / day | Stacked bar | count by `rule.level` bucket, date histogram 1d |
| MTTD trend | Line (8 weeks) | weekly avg MTTD |
| Closure rate in SLA | Metric / gauge | closed_in_SLA ÷ total |
| Top attackers | Data table | terms `data.srcip` / `data.win.eventdata.ipAddress`, level ≥ 10 |
| Top targets | Data table | terms `agent.name`, `data.win.eventdata.targetUserName` |
| ATT&CK techniques | Tag cloud / table | terms `rule.mitre.id` |

## Lab results (7-day window)

| KPI | Value |
|---|---|
| MTTD | 12 min (▼ 63 % vs week 1) |
| MTTR (P1/P2) | 2.6 h (from 7.9 h) |
| Alerts | 1,365 (9 critical · 61 high) |
| Closure rate in SLA | 93 % |
| True-positive rate | 34 % (from 11 %) |

**Top attackers:** 203.0.113.45 (212 alerts, NL VPS) · 198.51.100.77 (96, RU) · 192.0.2.140 (58, CN)
· 10.10.20.33 (21, internal) · 198.51.100.9 (17, Tor exit)

**Top targets:** SRV-DC01 (187) · UBU-WEB01 DMZ (143) · vpn-gw01 (120) · user a.mostafa (44)

> Replace the preview image with real screenshots from your Wazuh lab when available
> (`dashboards/` screenshots: Security events, MITRE ATT&CK module, custom SOC KPI dashboard).
