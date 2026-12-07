# Log Onboarding Evidence — Wazuh Lab

Configuration files used in the lab are in [`configs/`](configs):

| File | Purpose |
|---|---|
| [`ossec-agent-windows.conf`](configs/ossec-agent-windows.conf) | Windows agent: Security, Sysmon and PowerShell event channels |
| [`ossec-agent-linux.conf`](configs/ossec-agent-linux.conf) | Linux agent: auth.log, syslog, auditd, Nginx |
| [`manager-remote-syslog.conf`](configs/manager-remote-syslog.conf) | Manager syslog listener for pfSense / IDS / proxy |
| [`manager-aws-cloudtrail.conf`](configs/manager-aws-cloudtrail.conf) | CloudTrail pull from S3 |

## Verification

```text
$ sudo /var/ossec/bin/agent_control -l
ID: 001, Name: WIN11-FIN-07, IP: 10.10.20.47, Active
ID: 002, Name: SRV-DC01,     IP: 10.10.1.10,  Active
ID: 003, Name: UBU-WEB01,    IP: 10.10.5.20,  Active
ID: 004, Name: WIN10-HR-03,  IP: 10.10.20.33, Active

$ /var/ossec/bin/wazuh-logtest      # decoder / rule test for a 4625 event
**Phase 2: Completed decoding.
        name: 'windows_eventchannel'
**Phase 3: Completed filtering (rules).
        id: '60122'
        level: '5'
        description: 'Logon failure - Unknown user or bad password.'
```

## Onboarding checklist (per source)

1. Owner sign-off and data-classification check
2. Forwarding configured (agent `localfile`, syslog or API module)
3. Decoder test with `wazuh-logtest`
4. Events visible in Discover (`wazuh-alerts-*` / `wazuh-archives-*`)
5. Field mapping validated against [field-mapping.md](field-mapping.md)
6. Health alert enabled (agent disconnected / no events for 1 h)
