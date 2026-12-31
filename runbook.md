# IT Operations Runbook

## Alert Thresholds & Remediation Policy
1. **High CPU Usage (> 80%):**
   - Identify the top 3 CPU-consuming processes using `get_top_processes`.
   - Flag any non-system process consuming > 50% CPU.
   - Recommend terminating or restarting the offending process (do NOT kill OS/system processes).

2. **High Memory Usage (> 85%):**
   - Identify the highest RAM-consuming processes.
   - Recommend clearing cache or restarting memory-leaking apps.

3. **Disk Space Warning (> 90%):**
   - Report critical disk usage and recommend cleaning temp/log directories.

## Incident Report Format
Always summarize findings with:
- **Status:** HEALTHY / WARNING / CRITICAL
- **Root Cause:** Specific metric or process causing the issue
- **Recommended Action:** Step-by-step remediation
