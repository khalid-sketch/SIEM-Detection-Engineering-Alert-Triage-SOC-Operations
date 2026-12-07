# Triage Report #3 — UC-06 Outbound volume anomaly

| Field | Detail |
|---|---|
| **Case** | INC-2026-0153 |
| **Priority / verdict** | **P3 · False Positive** |
| **Alert** | UC-06 monitor (100150) · SRV-BKP01 · 2026-11-20 23:05 UTC · 4.2 GB in 1 hour |
| **Evidence** | Destination 52.95.x.x (AWS eu-south-1); process `veeam.backup.service`; TLS to `s3.amazonaws.com` |
| **Enrichment** | IP belongs to Amazon AS16509; CMDB: SRV-BKP01 runs nightly off-site backup (change CHG-2291) |
| **Scope** | Matches scheduled job window 23:00–01:00; same pattern on previous nights since new retention policy |
| **Actions** | Closed as benign; tuning ticket: exclude SRV-BKP01 → approved S3 bucket from UC-06 |
| **Verdict** | Authorized backup traffic — rule tuned; re-tested with rclone exfil simulation, still detected |

## Lessons learned
- Behavioral baselines must be refreshed after approved changes (new backup policy raised the volume).
- Exclusion scoped to **host + destination bucket**, not the whole AWS range, so real exfiltration to AWS is still caught.

## Lab-week triage outcome distribution
34 % true positive · 52 % false positive (tuned) · 14 % benign true positive (authorized activity).
