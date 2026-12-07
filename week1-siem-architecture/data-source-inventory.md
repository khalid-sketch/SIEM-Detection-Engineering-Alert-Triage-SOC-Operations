# Data Source Inventory

| # | Domain | Source | Log type / key events | Collection | Est. EPS | Priority |
|---|---|---|---|---|---|---|
| 1 | Endpoint | Windows 10/11 workstations (480) | Security 4624/4625/4688/4720, Sysmon 1/3/11/13 | Wazuh agent | 1,100 | Critical |
| 2 | Endpoint | Linux servers (35) | auth.log, auditd, syslog | Wazuh agent | 220 | High |
| 3 | Endpoint | EDR / Antivirus (Defender) | detections, quarantine | Agent (eventchannel) | 40 | Critical |
| 4 | Network | pfSense firewall ×2 | allow/deny, NAT, VPN sessions | Syslog TCP | 900 | Critical |
| 5 | Network | Suricata IDS | eve.json alerts, flows | Agent (json) | 300 | High |
| 6 | Network | DNS (Windows DNS / Pi-hole) | queries, responses | Agent | 420 | High |
| 7 | Network | Web proxy (Squid) | URL, user-agent, bytes | Syslog | 260 | Medium |
| 8 | Identity | Active Directory DCs ×2 | Kerberos 4768/4769/4771, group changes 4728/4732 | Wazuh agent | 180 | Critical |
| 9 | Identity | Entra ID / M365 | sign-in logs, MFA, risky users | office365 / ms-graph modules | 60 | Critical |
| 10 | Cloud | AWS CloudTrail + GuardDuty | API calls, IAM changes, findings | aws-s3 module | 90 | High |
| 11 | Application | Nginx web server / WAF | access, error, WAF blocks | Agent (logcollector) | 250 | High |
| 12 | Application | Email gateway | delivery, spam, attachments | Syslog | 60 | High |
| 13 | Application | ERP database (MSSQL) | logins, privileged queries | Agent | 30 | Medium |

**Total ≈ 3,460 EPS average.**

For every source the CMDB records: owner, log format, collection method, health check
(Wazuh rule 504 *agent disconnected* / last-seen alert) and retention tier.
