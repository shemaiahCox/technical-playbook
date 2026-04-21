# Dense command reference (cheatsheet)

Portable reminders. Prefer `man`, `tldr`, and `--help` on your machine for exact flags.

For **how these commands fit agent-style setup and troubleshooting** (clone → install → build → debug), see [agent-setup-and-troubleshooting-commands.md](agent-setup-and-troubleshooting-commands.md).

For **stdin / stdout / stderr** (what they are and why pipes exist), see [stdin-stdout-stderr-and-redirection.md](stdin-stdout-stderr-and-redirection.md).

---

## Navigation and files (Unix vs PowerShell)

| Task | Bash / Git Bash / WSL | PowerShell |
|------|------------------------|------------|
| Print working directory | `pwd` | `pwd` / `Get-Location` |
| List directory | `ls -la` | `Get-ChildItem` / `ls` / `dir` (aliases) |
| Change dir | `cd`, `cd ~`, `cd ..` | `Set-Location`, `cd` |
| Create dir | `mkdir -p a/b` | `New-Item -ItemType Directory -Path a\b -Force` |
| Copy recursive | `cp -r src dst` | `Copy-Item -Recurse src dst` |
| Move | `mv a b` | `Move-Item a b` |
| Delete recursive | `rm -rf dir` | `Remove-Item -Recurse -Force dir` |
| Read file | `cat f`, `less f` | `Get-Content f` |
| Line count | `wc -l f` | `Get-Content f` piped to `Measure-Object -Line` (see shells doc) |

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

## Redirection (bash) — read [stdin/stdout primer](stdin-stdout-stderr-and-redirection.md) first

| Pattern | Effect |
|---------|--------|
| `cmd > file` | Send **stdout** to file (overwrite) |
| `cmd >> file` | Append **stdout** to file |
| `cmd 2> err.log` | Send **stderr** only to file |
| `cmd 2>&1` | Send stderr to same place as stdout (merge before a pipe or file) |
| `cmd &> all.log` | Both stdout and stderr to one file (bash) |
| `cmd1 \| cmd2` | **Pipe:** stdout of left becomes stdin of right |

**PowerShell:** Same **`|`, `>`, `2>`** ideas for **native `.exe`** programs; cmdlets often use `Out-File` or `*` redirection in PowerShell 7+. See the streams doc.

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

## Same tasks: bash vs PowerShell (selected)

| Task | Bash | PowerShell |
|------|------|------------|
| List directory | `ls -la` | `Get-ChildItem` (`gci`, `dir`, `ls` aliases) |
| Read full file | `cat file` | `Get-Content file` |
| Search in files | `grep -r "foo" .` | `Select-String -Pattern "foo" -Path . -Recurse` |
| Filter objects/lines | `grep`, `awk` | `Where-Object` |
| Processes | `ps aux` | `Get-Process` |

**Filter running processes by property (example):**

```bash
# bash: not one-liner with ps; often ps aux | grep
ps aux | grep node
```

```powershell
Get-Process | Where-Object { $_.ProcessName -like '*node*' }
```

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
