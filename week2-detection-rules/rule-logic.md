# Rule Logic / Pseudocode

Three logic styles are used: **threshold** (count in a window), **sequence** (A then B)
and **behavioral** (deviation from a baseline).

## UC-01 Brute force — threshold
```text
WHERE event.category = authentication AND event.outcome = failure
GROUP BY source.ip
WINDOW 2 min
IF count >= 10 AND source.ip NOT IN scanners_list
THEN alert HIGH
```
Splunk equivalent:
```spl
index=wineventlog EventCode=4625
| bin _time span=2m
| stats count by src_ip, _time
| where count >= 10
```

## UC-02 Failures then success — sequence
```text
SEQUENCE BY user.name WITHIN 10 min
  [authentication failure] with count >= 5
  -> [authentication success]
THEN alert CRITICAL (attach source IPs, host, geo)
```

## UC-03 Impossible travel — behavioral
```text
FOR each successful login L for user U
  P = previous successful login of U
  d = geo_distance(L.source.ip, P.source.ip)   # km
  t = (L.time - P.time) in hours
  IF d / t > 900 km/h
     OR L.country NOT IN baseline_countries(U, last 30 days)
  THEN alert HIGH
EXCLUDE corporate VPN egress IPs, HR business-travel list
```
Implemented as an **OpenSearch Alerting** bucket-level monitor every 5 min on
`wazuh-alerts-*` (Entra ID / VPN logins) with a painless script for the distance.

## UC-04 Lateral movement — threshold + sequence
```text
WHERE event.code = 4624 AND logon_type IN (3, 10)
GROUP BY user.name, source.ip
WINDOW 15 min
IF distinct_count(host.name) >= 3          -> alert CRITICAL
OR event.code = 7045 AND service.name = "PSEXESVC"
   within 2 min of a type-3 logon on the same host  -> alert CRITICAL
```

## UC-05 Persistence — rule match + allow-list
```text
WHERE event.code IN (7045, 4698)
   OR (sysmon.event_id = 13 AND registry.path MATCHES "\CurrentVersion\Run")
  AND process.name NOT IN approved_installers
  AND host NOT IN gold_image_build_window
THEN alert HIGH
```

## UC-06 Data exfiltration — behavioral baseline
```text
baseline(host) = mean / stdev of bytes_out per hour over last 14 days
WHERE network.direction = outbound
  AND destination NOT IN (corporate_cloud, cdn_list)
IF bytes_out_1h > baseline.mean + 3 * baseline.stdev
   AND bytes_out_1h > 500 MB
THEN alert CRITICAL
     raise one level if destination is new or time is off-hours
```
OpenSearch query used by the monitor (hourly aggregation):
```json
{
  "size": 0,
  "query": { "bool": { "filter": [
    { "term": { "rule.groups": "pfsense" } },
    { "range": { "@timestamp": { "gte": "now-1h" } } }
  ] } },
  "aggs": { "by_host": {
    "terms": { "field": "data.srcip", "size": 50 },
    "aggs": { "bytes_out": { "sum": { "field": "data.bytes_out" } } }
  } }
}
```

## UC-07 Privileged group change — rule match
```text
WHERE event.code IN (4728, 4732, 4756)
  AND group.name IN (Administrators, Domain Admins, Enterprise Admins)
THEN alert HIGH  (auto-close if matching approved change ticket)
```

## UC-08 Encoded PowerShell — rule match + regex
```text
WHERE process.name = powershell.exe
  AND command_line MATCHES (?i)\s-(e|enc|encodedcommand)\s+[A-Za-z0-9+/=]{40,}
   OR script_block MATCHES (FromBase64String|IEX|DownloadString|Net.WebClient)
THEN alert HIGH ; decode base64 into the alert for the analyst
```
