# Normalized Field Mapping (raw → ECS-aligned schema)

| Normalized field (ECS) | Windows Security / Sysmon | Linux sshd (auth.log) | pfSense firewall | AWS CloudTrail | M365 / Entra ID |
|---|---|---|---|---|---|
| `@timestamp` | System.TimeCreated | syslog timestamp | syslog header time | eventTime | CreationTime |
| `event.code` / `event.action` | EventID (e.g. 4625) | "Failed password" | block / pass | eventName | Operation |
| `event.outcome` | Keywords (Audit Failure/Success) | Failed / Accepted | act | errorCode ? failure : success | ResultStatus |
| `user.name` | TargetUserName | user (regex) | — | userIdentity.userName | UserId |
| `source.ip` | IpAddress | from &lt;ip&gt; | src | sourceIPAddress | ClientIP |
| `destination.ip` / `.port` | — | host IP / 22 | dst / dstport | — | — |
| `host.name` | Computer | hostname | — | recipientAccountId | Workload |
| `process.name` / `process.command_line` | Image / CommandLine (Sysmon 1) | sshd | — | userAgent | — |
| `network.bytes` | — | — | bytes in/out | — | — |
| `source.geo.country_name` | GeoIP enrichment | GeoIP enrichment | GeoIP enrichment | GeoIP enrichment | ClientIP → GeoIP |
| `threat.technique.id` | rule.mitre.id (Wazuh) | rule.mitre.id | rule.mitre.id | rule.mitre.id | rule.mitre.id |

## Why normalize?
One rule — e.g. brute force on `source.ip` + `event.outcome:failure` — runs across Windows,
Linux and VPN logs instead of one rule per product.

## How
- Custom decoders in `/var/ossec/etc/decoders/local_decoder.xml` for non-standard sources.
- Index-template field aliases map Wazuh fields (`data.srcip`, `data.win.eventdata.ipAddress`) to ECS names.

## Quality checks
- < 1 % unparsed events (`wazuh-logtest` + Discover check per source).
- All timestamps in UTC, NTP-synced.
- IP fields mapped as type `ip`, numeric fields as `long`.
