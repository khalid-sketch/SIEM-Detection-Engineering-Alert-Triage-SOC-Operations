# SIEM Architecture — Medium Organization (≈580 assets)

```mermaid
flowchart LR
  subgraph SRC[1 · Data Sources]
    E[Endpoints<br/>Windows Event Log, Sysmon,<br/>Linux auditd / syslog]
    N[Network<br/>pfSense FW, Suricata IDS,<br/>DNS, proxy, VPN]
    I[Identity<br/>AD DCs, Entra ID sign-ins, MFA]
    C[Cloud<br/>AWS CloudTrail, GuardDuty,<br/>M365 Unified Audit Log]
    A[Applications<br/>Nginx/WAF, ERP DB, Email gateway]
  end
  subgraph COL[2 · Collection]
    AG[Wazuh Agents<br/>TLS 1514/tcp]
    SY[Syslog collector<br/>rsyslog relay]
    API[API pull modules<br/>aws-s3, office365, ms-graph]
  end
  subgraph PRO[3 · Processing & Storage]
    M[Wazuh Manager<br/>decoders → rules → MITRE tags<br/>CDB lists, Active Response]
    IDX[Filebeat → Wazuh Indexer<br/>OpenSearch, ILM hot→warm→cold]
    ARC[Archive S3 / NAS<br/>WORM + SHA-256]
    ENR[Enrichment<br/>GeoIP, CMDB, HR, TI feeds]
  end
  subgraph OUT[4 · Analytics & Response]
    D[Wazuh Dashboard<br/>KPIs, hunting]
    SO[SOAR — Shuffle]
    TH[Case mgmt — TheHive]
    LLM[Ollama LLM — local]
    AN[SOC Analysts L1/L2/L3]
  end
  E --> AG
  N --> SY
  I --> AG
  I --> API
  C --> API
  A --> AG
  A --> SY
  AG --> M
  SY --> M
  API --> M
  ENR --> M
  M --> IDX --> ARC
  IDX --> D
  M --> SO --> TH --> AN
  SO --> LLM
  D --> AN
```

![Architecture slide](../presentation/architecture.png)

## Sizing

| Item | Value |
|---|---|
| Average / peak events per second | ~3,500 EPS / 9,000 EPS |
| Raw ingestion | ≈180 GB/day → ≈65 GB/day indexed |
| Production HA | 2 Wazuh managers (cluster) + 3 indexer nodes |
| Lab | single-node all-in-one VM |

## Security of the SIEM itself

- Agent enrollment protected by password + TLS; agent ↔ manager traffic encrypted (AES).
- RBAC in Wazuh Dashboard (L1 read-only, L2 hunting, L3/admin rule management).
- SIEM components in a dedicated SOC VLAN; management access through jump host only.
- All servers NTP-synchronized; timestamps stored in UTC.
