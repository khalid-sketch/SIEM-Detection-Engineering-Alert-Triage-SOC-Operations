# Escalation Communication & Threat-Intel Enrichment

## Escalation email (INC-2026-0147)

> **To:** IR Lead (L3); IT Infrastructure Manager
> **Cc:** CISO
> **Subject:** [P1][INC-2026-0147] Compromised VPN account a.mostafa — contained
>
> **Summary:** At 02:14 UTC the SIEM detected 212 failed VPN logins followed by a successful
> login for **a.mostafa** from 203.0.113.45 (VPS, Netherlands). The MFA push was approved,
> indicating MFA fatigue.
>
> **Impact:** 6-minute session; read access to `\\FS01\Finance`. No malware or lateral movement observed.
>
> **Actions taken (02:31):** session terminated · account disabled · IP blocked · password reset
> pending user verification.
>
> **Requested from L3 / IT:**
> 1. Review FS01 file-access audit for data accessed.
> 2. Approve MFA number matching for all users today.
> 3. Decide on user notification.
>
> **Next update:** 04:00 UTC or sooner if scope changes.
>
> — SOC L2 Analyst, NileTech SOC

## Escalation matrix

| Level | Who | When |
|---|---|---|
| L1 | SOC analyst | All alerts, initial triage |
| L2 | Senior analyst | True positives, P2+, scoping |
| L3 / IR | IR lead, CISO | P1, data at risk, legal impact |
| Business | IT, HR, Legal | Account actions, staff issues, regulatory notification |

## Threat-intel enrichment of 203.0.113.45

| Source | Result |
|---|---|
| AbuseIPDB | Confidence 100 % · 1,482 reports (brute force) |
| VirusTotal | 9 / 94 engines malicious |
| AlienVault OTX | 2 pulses: "VPN password spraying 2026" |
| GeoIP / ASN | NL · VPS hosting provider |
| Internal SIEM | First seen 2026-11-17, 3 targeted users |
