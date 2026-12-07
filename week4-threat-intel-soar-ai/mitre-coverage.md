# MITRE ATT&CK Coverage Map (Enterprise — priority techniques)

Priority techniques were selected from the threat profile (ransomware and credential-theft
groups targeting MENA organizations).

![MITRE coverage](../presentation/mitre-coverage.png)

Legend: 🟢 covered (tested rule) · 🟡 partial (data available, no tested rule) · 🔴 gap (no data source)

| Tactic | Techniques |
|---|---|
| Initial Access | 🟢 T1566 Phishing · 🟢 T1078 Valid Accounts · 🟡 T1190 Exploit Public-Facing App |
| Execution | 🟢 T1059.001 PowerShell · 🟢 T1204 User Execution · 🟡 T1047 WMI |
| Persistence | 🟢 T1543.003 Windows Service · 🟢 T1053.005 Scheduled Task · 🟢 T1547.001 Run Keys · 🟡 T1136 Create Account |
| Privilege Escalation | 🟢 T1098 Account Manipulation · 🔴 T1068 Exploitation for Priv. Esc. |
| Defense Evasion | 🟢 T1027 Obfuscation · 🟡 T1070 Indicator Removal · 🔴 T1562 Impair Defenses |
| Credential Access | 🟢 T1110 Brute Force · 🟢 T1621 MFA Request Generation · 🟡 T1003 OS Credential Dumping |
| Discovery | 🟡 T1087 Account Discovery · 🟢 T1046 Network Service Discovery |
| Lateral Movement | 🟢 T1021.002 SMB/Admin Shares · 🟢 T1021.001 RDP · 🟡 T1570 Lateral Tool Transfer |
| Command & Control | 🟢 T1071.001 Web Protocols · 🟡 T1071.004 DNS · 🔴 T1572 Protocol Tunneling |
| Exfiltration | 🟢 T1048 Alternative Protocol · 🟢 T1041 Over C2 Channel · 🟡 T1567 Over Web Service |
| Impact | 🟡 T1486 Data Encrypted for Impact · 🔴 T1490 Inhibit System Recovery |

## Coverage

| Status | Count |
|---|---|
| Covered | 17 |
| Partial | 10 |
| Gap | 4 |
| **Total priority techniques** | **31** |

**Coverage: 17 / 31 = 55 % full · 87 % including partial.**

## Next steps
- Sysmon event 10 (LSASS access) → detection for T1003.
- EDR tamper / service-stop alerts → T1562.
- DNS analytics (query length, entropy, volume) → T1071.004 / T1572.
- `vssadmin delete shadows` / `wbadmin` detection → T1490.

An ATT&CK Navigator layer is provided in [`mitre-navigator-layer.json`](mitre-navigator-layer.json).
