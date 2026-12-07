# Log Retention & Storage Plan

| Tier | Data | Retention | Storage / format | Purpose |
|---|---|---|---|---|
| **Hot** | All normalized alerts & events | 0–30 days | Wazuh Indexer SSD, 1 replica | Real-time detection, triage, hunting |
| **Warm** | Events, reduced replicas | 31–90 days | HDD nodes, force-merged | Investigations, monthly reporting |
| **Cold** | Security-relevant raw logs (auth, FW, cloud, DC) | 91 days – 1 year | Searchable snapshots on S3 | Incident look-back, audit queries |
| **Archive** | All raw logs (compressed `.gz`) | 1 – 5 years | S3 Glacier / NAS, WORM + SHA-256 | Legal, regulatory and forensic needs |

## Drivers
- Egypt Personal Data Protection Law 151/2020 and internal policy — keep only what is needed.
- PCI-DSS 10.5.1 (if card data is in scope): 12 months, with 3 months immediately available.
- Attacker dwell time is often weeks → keep ≥ 90 days searchable.

## Capacity estimate
- 65 GB/day indexed × 30 days hot ≈ **2.0 TB** (≈3.9 TB with replica)
- Warm 60 days ≈ 3.9 TB · Cold 9 months ≈ 6 TB (compressed snapshots)

## ISM policy (OpenSearch Index State Management)

```json
{
  "policy": {
    "description": "wazuh-alerts retention",
    "default_state": "hot",
    "states": [
      { "name": "hot",  "actions": [{ "rollover": { "min_index_age": "1d" } }],
        "transitions": [{ "state_name": "warm", "conditions": { "min_index_age": "30d" } }] },
      { "name": "warm", "actions": [{ "replica_count": { "number_of_replicas": 0 } }, { "force_merge": { "max_num_segments": 1 } }],
        "transitions": [{ "state_name": "cold", "conditions": { "min_index_age": "90d" } }] },
      { "name": "cold", "actions": [{ "read_only": {} }],
        "transitions": [{ "state_name": "delete", "conditions": { "min_index_age": "365d" } }] },
      { "name": "delete", "actions": [{ "delete": {} }] }
    ],
    "ism_template": [{ "index_patterns": ["wazuh-alerts-*"] }]
  }
}
```
