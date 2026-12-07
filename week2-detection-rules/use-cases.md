# Detection Use-Case Document

Each use case documents: objective, trigger logic, data sources, ATT&CK mapping,
known false-positive sources and the response action. Rules are in
[`rules/local_rules.xml`](rules/local_rules.xml); logic in [`rule-logic.md`](rule-logic.md).

| ID | Use case | Logic type | Data sources | MITRE ATT&CK | Severity | Rule ID |
|---|---|---|---|---|---|---|
| UC-01 | Brute force — many failed logons from one source | Threshold | Win 4625, sshd, VPN | T1110.001 | High | 100100 / 100103 |
| UC-01b | Low-and-slow brute force (added after testing) | Threshold (24 h) | Win 4625 | T1110.003 | Medium | 100102 |
| UC-02 | Brute force followed by successful login | Sequence | Win 4625 → 4624, sshd | T1110 → T1078 | Critical | 100101 |
| UC-03 | Suspicious login — impossible travel / new country | Behavioral | Entra ID, VPN + GeoIP | T1078.004 | High | monitor 100110 |
| UC-04 | Lateral movement — one account to ≥3 hosts / PsExec | Threshold + sequence | Win 4624 (type 3/10), 7045 | T1021.002, T1570 | Critical | 100120 / 100121 |
| UC-05 | Persistence — new service / scheduled task / Run key | Rule match + allow-list | Win 7045, 4698, Sysmon 13 | T1543.003, T1053.005, T1547.001 | High | 100130–100133 |
| UC-06 | Data exfiltration — outbound volume anomaly | Behavioral baseline | pfSense, proxy bytes | T1048, T1041 | Critical | monitor 100150 |
| UC-07 | Account added to privileged group | Rule match | AD 4728/4732/4756 | T1098 | High | 100160 |
| UC-08 | Encoded / obfuscated PowerShell | Rule match + regex | PS 4104, Sysmon 1 | T1059.001, T1027 | High | 100170 / 100171 |

## Use-case details

### UC-01 Brute force
- **Objective:** detect password guessing against Windows, SSH and VPN.
- **Trigger:** ≥10 failures from the same source IP in 2 min.
- **Known FPs:** vulnerability scanner, misconfigured service account.
- **Response:** block source IP, check for any following success (UC-02), notify account owner.

### UC-02 Brute force → success
- **Objective:** catch the moment guessing succeeds.
- **Trigger:** ≥5 failures then a success for the same user within 10 min.
- **Known FPs:** user who forgot password then succeeded from the office IP.
- **Response:** P1 — kill sessions, disable account, reset password, review MFA logs.

### UC-03 Impossible travel / new country
- **Objective:** detect stolen-credential logins.
- **Trigger:** travel speed > 900 km/h between consecutive logins, or country not seen for the user in 30 days.
- **Known FPs:** corporate VPN egress, mobile carriers, real business travel.
- **Response:** verify with user, revoke sessions, enforce MFA re-registration if confirmed.

### UC-04 Lateral movement
- **Objective:** detect an account spreading across hosts.
- **Trigger:** network/RDP logons to ≥3 distinct hosts in 15 min, or PsExec service install.
- **Known FPs:** SCCM, backup and monitoring service accounts.
- **Response:** isolate source host, disable account, hunt for credential dumping.

### UC-05 Persistence
- **Objective:** detect footholds that survive reboot.
- **Trigger:** new service (7045), scheduled task (4698), Run-key write (Sysmon 13) by non-approved process.
- **Known FPs:** software deployment / patch windows (suppressed by rule 100133).
- **Response:** check binary hash and signer, remove persistence, investigate parent process.

### UC-06 Data exfiltration
- **Objective:** detect large unexpected uploads.
- **Trigger:** outbound bytes in 1 h > baseline mean + 3σ (14-day) and > 500 MB, destination not approved.
- **Known FPs:** backups, cloud sync, software uploads.
- **Response:** block destination, identify process and data, involve DPO/legal if personal data.

### UC-07 Privileged group change
- **Trigger:** member added to Administrators / Domain Admins / Enterprise Admins.
- **Response:** confirm against approved change ticket; otherwise remove member and investigate.

### UC-08 Encoded PowerShell
- **Trigger:** `-enc` / `-EncodedCommand` with long base64, or script block with download / IEX patterns.
- **Known FPs:** Intune/SCCM management scripts (excluded by hash).
- **Response:** decode command, isolate host if malicious, trace parent (often Office → phishing).
