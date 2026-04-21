# Dense command reference (cheatsheet)

Portable reminders. Prefer `man`, `tldr`, and `--help` on your machine for exact flags.

For **how these commands fit agent-style setup and troubleshooting** (clone → install → build → debug), see [agent-setup-and-troubleshooting-commands.md](agent-setup-and-troubleshooting-commands.md).

---

## Navigation and files (Unix)

| Command | Purpose |
|---------|---------|
| `pwd` | Print working directory |
| `ls -la` | List all, details |
| `cd -` | Previous directory |
| `cp -r src dst` | Recursive copy |
| `mv a b` | Move/rename |
| `rm -rf dir` | **Destructive** recursive delete |
| `mkdir -p a/b` | Create parents |
| `touch f` | Create/ctime bump |
| `cat f` | Print file |
| `less f` | Paged read |
| `head -n 20 f` / `tail -n 20 f` | First/last lines |
| `tail -f f` | Follow log growth |

---

## Redirection (bash)

| Pattern | Effect |
|---------|--------|
| `cmd > file` | Overwrite stdout |
| `cmd >> file` | Append stdout |
| `cmd 2> err.log` | Redirect stderr |
| `cmd &> all.log` | Both streams (bash) |
| `cmd1 \| cmd2` | Pipe stdout → stdin |

---

## Text search and transform (Unix)

| Command | Purpose |
|---------|---------|
| `grep -RIn pattern dir` | Recursive search (careful with binary) |
| `grep -E` | Extended regex |
| `sed 's/a/b/g' file` | Stream edit |
| `awk '{print $1}'` | Column processing |
| `sort`, `uniq -c` | Sorting, frequency counts |
| `cut -d, -f1` | Delimited fields |
| `wc -l` | Line count |
| `diff -u a b` | Unified diff |

---

## PowerShell equivalents (selected)

| Task | Example |
|------|---------|
| List | `Get-ChildItem` / `gci` / `dir` |
| Read file | `Get-Content -Path file` |
| Select string | `Select-String -Pattern "foo" -Path .\*.ps1` |
| Where filter | `Get-Process \| Where-Object { $_.CPU -gt 5 }` |

---

## Git (ultra-short)

```bash
git status
git add -A
git commit -m "msg"
git push
git pull --rebase
git stash
git log --oneline --graph -20
git diff
git branch -vv
```

---

## Compression

```bash
gzip file            # → file.gz
gunzip file.gz
tar czf a.tgz dir/
tar xzf a.tgz
```

---

## Network (Unix)

| Command | Purpose |
|---------|---------|
| `ping host` | ICMP echo (may be blocked) |
| `curl` | HTTP(S) and more |
| `nc -vz host 443` | Probe TCP port (if netcat available) |
| `dig`, `nslookup` | DNS |
| `ss -lntp` / `netstat` | Listening sockets (tool varies) |

---

## `chmod` quick map (octal)

- `7` `rwx` — read+write+execute  
- `6` `rw-`  
- `4` `r--`  
- `5` `r-x`  
- `0` `---`

Example: `chmod 640 file` = `rw-r-----`.

---

## Node / npm (short)

```bash
node -v
npm -v
npm install
npm ci
npm run build
npx eslint .
```

---

## Python venv (short)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows: `.\venv\Scripts\Activate.ps1`.

---

## Help systems

- `man git` — manual pages (Unix).
- **`tldr command`** — simplified examples (install `tldr` / `tealdeer`).
- **`--help`** — almost always first stop.

---

## Agents: before running unknown commands

1. Identify **shell** and **OS**.
2. Resolve **paths** (`.` vs repo root).
3. Classify **read vs write vs network vs delete**.
4. For **package/install** commands, confirm **scope** (global vs project).
5. Prefer **dry-run** flags when tools offer them.
