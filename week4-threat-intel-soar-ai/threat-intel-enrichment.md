# Threat Intel Enrichment Report — IOC Integration

## Integration design

```mermaid
flowchart LR
  OTX[AlienVault OTX] --> MISP
  ABUSE[abuse.ch<br/>URLhaus · MalwareBazaar · ThreatFox] --> MISP
  MISP -- hourly export --> CDB[Wazuh CDB lists<br/>malicious-ip · -domains · -hashes]
  CDB --> RULES[Rules 100200-100201]
  VT[VirusTotal API] --> WZ[Wazuh VirusTotal integration<br/>FIM hashes]
  RULES --> ALERT[TI-match alerts]
  WZ --> ALERT
```

- **MISP** syncs OTX and abuse.ch feeds every hour.
- IOCs exported to Wazuh **CDB lists** (`etc/lists/malicious-ip`, `malicious-domains`, `malicious-hashes`).
- Rules **100200–100201** ([local_rules.xml](../week2-detection-rules/rules/local_rules.xml)) match
  Sysmon network connections and firewall traffic against the lists → alert level 10–12.
- Wazuh **VirusTotal integration** checks hashes of files changed under FIM-monitored paths.
- **IOC aging:** IP 30 days · domain 90 days · hash 1 year.

### Wazuh configuration

```xml
<!-- ossec.conf (manager) -->
<ruleset>
  <list>etc/lists/malicious-ip</list>
  <list>etc/lists/malicious-domains</list>
</ruleset>

<integration>
  <name>virustotal</name>
  <api_key>REPLACE_WITH_API_KEY</api_key>
  <group>syscheck</group>
  <alert_format>json</alert_format>
</integration>
```

```bash
# Export MISP IPs to a CDB list (cron, hourly)
curl -s -H "Authorization: $MISP_KEY" -H "Accept: application/json" \
  "https://misp.local/attributes/restSearch/returnFormat:text/type:ip-dst/to_ids:1/last:30d" \
  | sed 's/$/:/' > /var/ossec/etc/lists/malicious-ip
systemctl restart wazuh-manager
```

## IOC enrichment results (lab)

| IOC | Type | Sources / score | First seen in SIEM | ATT&CK | Action |
|---|---|---|---|---|---|
| 203.0.113.45 | IPv4 | AbuseIPDB 100 · OTX | 2026-11-17 | T1110.003 | Blocked on firewall |
| 198.51.100.77 | IPv4 | AbuseIPDB 87 · ThreatFox C2 | 2026-11-19 | T1071.001 | Blocked on firewall |
| invoice-portal[.]top | Domain | URLhaus · VT 14/94 | 2026-11-19 | T1566.002 | DNS sinkhole |
| a3f9…7c21 (a.ps1) | SHA-256 | MalwareBazaar: AgentTesla | 2026-11-19 | T1059.001 | EDR block |
| update-msft[.]net | Domain | OTX pulse · newly registered | 2026-11-21 | T1071.004 | DNS sinkhole |
| 5d1e…b08a (inv.docm) | SHA-256 | VT 31/62 · macro dropper | 2026-11-19 | T1204.002 | Mail gateway block |

| Metric | Value |
|---|---|
| IOCs ingested | 48,310 |
| TI matches (7 days) | 37 |
| Average enrichment time | < 20 s |

> IOC values are generated for the lab scenario; IPs use RFC 5737 documentation ranges and domains are defanged.
