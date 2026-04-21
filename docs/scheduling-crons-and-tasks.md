# Scheduling: cron (Linux/macOS servers) and Windows Task Scheduler

Scheduled jobs run commands **without an interactive login**: backups, cleanup, report emails, queue workers, cert renewals.

---

## Linux cron

### Crontab files

Per-user:

```bash
crontab -e    # edit
crontab -l    # list
```

System-wide: `/etc/crontab`, `/etc/cron.d/*` (distribution-dependent).

### Five-field syntax (most common)

```text
* * * * * command
│ │ │ │ │
│ │ │ │ └─── day of week (0-7) (0 and 7 = Sunday)
│ │ │ └───── month (1-12)
│ │ └─────── day of month (1-31)
│ └───────── hour (0-23)
└─────────── minute (0-59)
```

Examples:

```text
*/15 * * * * /usr/local/bin/check-health.sh   # every 15 minutes
0 3 * * * /opt/scripts/backup.sh               # 03:00 daily
0 9 * * 1 /opt/scripts/weekly-report.sh        # Monday 09:00
```

### Environment and PATH in cron

Cron jobs run with **minimal environment**—often no `.bashrc`, different `PATH`, no GUI keychain.

**Best practices:**

- Use **absolute paths** to scripts and interpreters: `/usr/bin/python3 /opt/app/job.py`.
- Set needed vars **inside** the cron line or `crontab`:

```text
PATH=/usr/local/bin:/usr/bin
SHELL=/bin/bash
0 * * * * /opt/app/hourly.sh
```

- **Log** stdout/stderr:

```text
0 * * * * /opt/app/hourly.sh >> /var/log/hourly.log 2>&1
```

### Timezones

`cron` typically uses the **server’s local timezone** unless configured otherwise. For UTC-only ops, set TZ explicitly or use `systemd` timers with documented behavior.

### systemd timers (alternative)

Many distros prefer **`systemd` timers** over cron for service integration, logging via `journalctl`, and dependency ordering. Worth learning if you manage modern Linux services.

---

## Windows Task Scheduler

### GUI path

**Task Scheduler** (`taskschd.msc`): create **Trigger** (schedule), **Action** (program/script), **Principal** (which user, highest privileges), **Conditions** (AC power, idle).

### PowerShell (sketch)

```powershell
$action = New-ScheduledTaskAction -Execute "PowerShell.exe" -Argument "-File C:\scripts\job.ps1"
$trigger = New-ScheduledTaskTrigger -Daily -At 3am
Register-ScheduledTask -TaskName "NightlyBackup" -Action $action -Trigger $trigger -User "DOMAIN\user"
```

**Elevation:** tasks needing admin rights must run under an account allowed to elevate or use a dedicated service account with least privilege.

### PATH and working directory

Set **“Start in”** (working directory) for tasks that assume relative paths.

---

## Idempotency and safety

Good scheduled jobs:

- **Exit non-zero** on failure so monitoring/alerts can fire.
- **Lock** against overlap (two runs at once)—use `flock`, PID files, or job queues.
- **Do not embed secrets** in plain cron lines in shared servers—use secret stores or restricted files with correct permissions.

---

## Logs

- Linux: app logs under `/var/log/...`, or `journalctl -u unit`.
- Windows: **Event Viewer**, task **History** tab.

---

## Agent caution

Provisioning cron/Task Scheduler remotely can affect production. Confirm:

- exact schedule,
- account running the job,
- network side effects,
- rollback if the job misbehaves.
