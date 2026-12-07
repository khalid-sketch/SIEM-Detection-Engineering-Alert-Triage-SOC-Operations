# Triage Report #1 — UC-02 Brute force → successful VPN login

| Field | Detail |
|---|---|
| **Case** | INC-2026-0147 |
| **Priority / verdict** | **P1 · True Positive** |
| **Alert** | Rule 100101 · 2026-11-18 02:14 UTC · user **a.mostafa** |
| **Evidence** | 212 failed logons from 203.0.113.45 in 9 minutes, then success on vpn-gw01; MFA push approved (MFA fatigue) |
| **Enrichment** | AbuseIPDB 100 % · VirusTotal 9/94 malicious · ASN = VPS hosting provider (NL); user normally logs in from Cairo only |
| **Scope** | Session accessed `\\FS01\Finance` for 6 minutes; no new processes on endpoints; no other accounts succeeded |
| **Actions** | VPN session killed, account disabled, password reset, MFA number matching enforced, IP blocked on firewall |
| **Verdict** | Credential compromise via password spraying + MFA fatigue |
| **ATT&CK** | T1110.003 Password Spraying · T1621 MFA Request Generation · T1078 Valid Accounts |

## Timeline (UTC)
| Time | Event |
|---|---|
| 02:05 | First failed VPN logon from 203.0.113.45 |
| 02:14 | Successful logon after MFA push approved → rule 100101 fires |
| 02:16 | L1 acknowledges (MTTA 2 min) |
| 02:22 | Enrichment complete, escalated to L2 as P1 |
| 02:31 | Session terminated, account disabled, IP blocked |
| 03:10 | Escalation email sent to IR lead ([escalation-communication.md](../escalation-communication.md)) |

## Recommendations
- Enforce MFA number matching for all users.
- Add 203.0.113.45 and related infrastructure to MISP.
- Review FS01 file-access audit for data accessed during the session.
