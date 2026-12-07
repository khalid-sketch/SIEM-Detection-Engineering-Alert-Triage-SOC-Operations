# Sample Output — Alert 100170 (AI-draft, verified by analyst)

Command: `python triage_assist.py sample_alert_100170.json`

**Summary:** WINWORD.EXE on WIN11-FIN-07 launched hidden PowerShell with a base64-encoded
command that downloads `a.ps1` from a newly registered domain. This is consistent with a
macro-based phishing loader.

**ATT&CK:** T1566.001 Spearphishing Attachment · T1204.002 Malicious File ·
T1059.001 PowerShell · T1027 Obfuscated Files or Information

**Investigation questions:**
1. Who else received the same email?
2. Did `a.ps1` execute and what did it drop?
3. Any outbound connections from the host after 10:42?
4. Any new persistence (services, scheduled tasks, Run keys) on the host?
5. Did the user enter credentials on any page?

**Priority:** P2 — finance workstation, execution confirmed, no exfiltration observed yet.

---
*Analyst check:* the model's claim that "the payload established C2" in one test run was not
supported by the alert data and was removed — verification step remains mandatory.
