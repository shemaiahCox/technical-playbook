# Extras: SSH, jq, processes, disks, Docker CLI, security

Supporting skills that appear constantly next to core CLI work.

---

## SSH (secure shell)

**Purpose:** Encrypted remote shell and file copy. **Identity** is usually **public/private key pairs**.

### Key concepts

| File | Role |
|------|------|
| `~/.ssh/id_ed25519` | Private key — **never** share |
| `~/.ssh/id_ed25519.pub` | Public key — add to GitHub, servers |
| `~/.ssh/config` | Host aliases, IdentityFile, forward agent rules |
| `~/.ssh/known_hosts` | Server host key fingerprints |

### Common commands

```bash
ssh user@host
ssh -i ~/.ssh/custom_key user@host
scp local.txt user@host:/remote/path/
sftp user@host
```

### `ssh-agent` (avoid retyping passphrase)

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

On Windows, OpenSSH agent service may integrate with OS key storage.

### Git over SSH

Remote URL form:

```text
git@github.com:user/repo.git
```

Test:

```bash
ssh -T git@github.com
```

### Hardening mindset

- Disable password auth on servers when keys are enforced.
- **ForwardAgent** only when necessary—agent forwarding can be abused on untrusted servers.

---

## `jq` (JSON in the shell)

Parse/filter JSON without custom scripts.

```bash
curl -s https://api.github.com/repos/octocat/Hello-World | jq .
echo '{"a":1,"b":{"c":2}}' | jq '.b.c'
```

Common patterns:

- **Select array fields:** `jq '.items[].name'`
- **Filter:** `jq '.users[] | select(.active==true)'`

Install: `apt install jq`, `brew install jq`, Windows `winget install jqlang.jq`.

---

## Processes and signals (Unix)

| Command | Purpose |
|---------|---------|
| `ps aux` / `ps -ef` | Process list |
| `top` / `htop` | Live view |
| `kill PID` | Default SIGTERM (polite) |
| `kill -9 PID` | SIGKILL (last resort) |
| `nohup cmd &` | Survive hangup (legacy; prefer systemd) |

**Signals:** `SIGTERM` allows cleanup; `SIGKILL` cannot be caught.

### Windows

- **Task Manager**, **`Get-Process`**, **`Stop-Process`** in PowerShell.
- Service lifecycle differs from Unix daemons.

---

## Disk and space

Same goals on Linux servers vs Windows workstation—different commands.

| Goal | Bash / Linux / macOS / Git Bash | PowerShell (Windows) |
|------|----------------------------------|-------------------------|
| Disk usage per filesystem | `df -h` | `Get-PSDrive C` (or `Get-Volume`) |
| Folder size in current dir | `du -sh *` | Nested sizes: `Get-ChildItem` + measure (slow) or Sysinternals `du` if installed |
| One-level summary under `~` | `du -h -d1 ~` | Similar idea with targeted `Get-ChildItem` paths—avoid full-disk recurse in PS (slow) |

### Bash / Unix

```bash
df -h              # filesystem usage
du -sh *           # directory sizes in cwd
du -h -d1 ~        # one level deep summary
```

### PowerShell (Windows)

```powershell
Get-PSDrive C                              # free space on C:
# Avoid naïve full-disk recurse; target a folder if needed:
Get-ChildItem .\node_modules -ErrorAction SilentlyContinue |
  Measure-Object -Property Length -Sum
```

---

## Find files quickly

- **ripgrep** `rg` — fast recursive search respecting `.gitignore`.
- **`fd`** — ergonomic `find` alternative.

```bash
rg "TODO"
fd netlify.toml
```

---

## Docker CLI (essentials)

Containers package **apps plus dependencies** as immutable-ish filesystem snapshots.

| Command | Meaning |
|---------|---------|
| `docker ps` | Running containers |
| `docker ps -a` | Include stopped |
| `docker images` | Local images |
| `docker pull nginx` | Download image |
| `docker run -it --rm ubuntu bash` | Interactive shell, delete on exit |
| `docker build -t myapp .` | Build from `Dockerfile` |
| `docker logs -f container` | Follow logs |
| `docker exec -it container bash` | Shell inside running container |

**Compose:** `docker compose up -d` reads `compose.yaml` for multi-service dev stacks.

Security: **root inside container ≠ secure by default**; follow least privilege, read-only roots where possible, scan images.

---

## `make` and task runners

- **`Makefile`**: declares targets and dependencies; ubiquitous in C/C++ world; also used for polyglot shortcuts (`make test`).
- **npm scripts**: JS ecosystem standard for `test`, `build`, `lint`.

---

## Security hygiene for devs

1. **Secrets:** never commit `.env`; rotate on leak; prefer vaults (1Password, cloud secret managers).
2. **Dependencies:** review lockfile diffs; enable GitHub Dependabot or similar.
3. **Supply chain:** pin actions in CI to commit SHAs when paranoid (`uses: actions/checkout@abc123...`).
4. **Shell history:** aware `HISTFILE` may contain tokens—prefer short-lived tokens.
5. **Clipboard:** pasting multi-line `curl | bash` from random sites is high risk.
6. **sudo:** only when necessary; understand what a script does before piping to `sudo bash`.

---

## `tar` / archives (frequent in ops)

```bash
tar czf backup.tgz folder/      # gzip compress
tar xzf backup.tgz              # extract
zip -r archive.zip dir/
```

---

## TLS certificates (ops awareness)

- **Let's Encrypt** with **certbot** automates HTTP-01/DNS challenges.
- Know difference between **certificate**, **private key**, and **chain**.
- Renewal jobs often run via **cron** or **systemd timers**.
