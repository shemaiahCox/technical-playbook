# Environment variables and PATH

**Bash vs PowerShell:** Whenever this doc shows **bash** commands (`export`, `echo $PATH`), the **PowerShell** equivalent is in the same section or the table below so you can work from either shell on Windows.

**Related:** [stdin, stdout, stderr](stdin-stdout-stderr-and-redirection.md) (how programs print output—separate topic from env vars, but both show up in tutorials).

## What is an environment variable?

A **name=value** pair that the operating system passes into every **child process** when a program starts. Think of it as **context your programs inherit** without reading a file first: *where is home?*, *which language?*, *which API URL?*

**Why it matters:**

- **Scripts and apps** read env vars to configure behavior (`NODE_ENV=production`).
- **The shell** reads **`PATH`** to know **which folders to search** when you type `node` instead of `C:\Program Files\nodejs\node.exe`.
- **Security:** secrets are often env vars in development—never treat them as “private” in logs or screenshots.

Operating systems copy the environment when a program starts; shells let you read and set values for the **current session**—and sometimes **persist** them (e.g. **Linux:** `~/.bashrc`; **Windows:** System Properties → Environment Variables, or **PowerShell** `$PROFILE`).

Common examples:

| Name | Typical meaning |
|------|------------------|
| `PATH` | Ordered list of directories to search for executables |
| `HOME` / `USERPROFILE` | User’s home directory |
| `SHELL` | Default interactive shell (Unix) |
| `LANG` / `LC_*` | Locale (sorting, encoding, date formats) |
| `NODE_ENV` | Node convention: `development` / `production` |
| `TEMP` / `TMP` | Temp directory |

---

## Inspecting variables

| Goal | Bash / zsh | PowerShell |
|------|------------|------------|
| Show **all** variables | `printenv` or `env` | `Get-ChildItem Env:` |
| Show **one** variable | `echo "$PATH"` or `printenv PATH` | `$env:PATH` |
| Find vars matching text | Pipe `env` output to `grep` (see bash block) | Filter with `Where-Object` on `Name` / `Value` (see PowerShell block) |

### Bash / zsh (examples)

```bash
printenv              # all variables
printenv PATH
echo "$PATH"
env | grep NODE
```

### PowerShell (same goals)

```powershell
Get-ChildItem Env:                    # list all; like printenv
$env:PATH                            # one variable; note the $env: prefix
$env:PATH -split ';'                 # Windows: each PATH entry on its own line
Get-ChildItem Env:PATH               # object with name + value
Get-ChildItem Env: | Where-Object Name -like '*NODE*'   # filter (like env | grep NODE)
```

### Windows CMD (legacy)

```cmd
set
echo %PATH%
```

---

## What `PATH` is

`PATH` is a **search path**: one long string containing **directories**, in order, separated by a character:

- **Linux/macOS/Git Bash:** **`:`** (colon), e.g. `/usr/local/bin:/usr/bin:/bin`
- **Windows:** **`;`** (semicolon), e.g. `C:\Windows\System32;C:\Program Files\nodejs`

When you type `node` (no path), the OS **does not** search the whole disk—it walks **`PATH` left to right** and runs the **first** matching executable it finds.

**Why use PATH instead of full paths every time?**

- You can run `git`, `python`, `node` from any directory.
- Installers and version managers **prepend** a folder (e.g. `fnm` shim) so the **right** version wins.

**First match wins.** If two `node` binaries exist on `PATH`, the **earlier** directory wins—classic cause of “wrong Node version.”

---

## How executables are found

1. If you run **`C:\Program Files\nodejs\node.exe`** (full path), **no PATH search**—Windows runs that file directly.
2. If you run **`node`**, the shell resolves it via **`PATH`** (and on Windows, **PATHEXT** lists valid extensions like `.EXE`, `.CMD`, `.BAT`).

| Shell | Command | What it tells you |
|--------|---------|-------------------|
| Bash | `command -v node` | Path or shell builtin—**preferred** on Unix |
| Bash | `which node` | Common but not always installed |
| PowerShell | `Get-Command node` | Shows **CommandType**, **Source** path |
| PowerShell | `where.exe node` | Windows `where` (if multiple matches) |

---

## Changing PATH for one session

### Bash

```bash
export PATH="/usr/local/bin:$PATH"    # prepend
export PATH="$PATH:/opt/extra/bin"    # append
```

### PowerShell (session)

```powershell
$env:PATH = "C:\tools\bin;$env:PATH"
```

### Persisting (examples)

- **Linux/macOS:** `~/.bashrc`, `~/.zshrc`, or `/etc/paths` / `/etc/environment` (OS-specific).
- **Windows GUI:** *System Properties → Environment Variables*.
- **PowerShell profile:** set `$env:PATH` in `$PROFILE` (user-scope caution).

**Recommendation:** For language runtimes, prefer **version managers** (nvm, fnm, etc.) that swap PATH for you.

---

## Dotenv files (`.env`)

Many frameworks load **`.env`** at runtime **for apps**, not for the whole OS.

- **Never commit** real `.env` to Git.
- Commit **`.env.example`** with dummy keys describing required variables.
- Shells do **not** load `.env` automatically unless you `source` or use a tool.

Example workflow:

```bash
cp .env.example .env
# edit .env locally
```

---

## Common PATH problems

| Symptom | Likely cause |
|---------|----------------|
| `command not found` | Directory not on PATH, or typo |
| Wrong Node/npm version | Multiple installs; PATH order picks the wrong one |
| Works in GUI app but not in terminal | Different environment; login vs non-login shell |
| Works in IDE but not in CI | CI image has different PATH |

**Debug strategy:**

1. `echo $PATH` / `$env:PATH` and locate duplicates.
2. `command -v node` / `Get-Command node`.
3. On Windows, check **User vs System** PATH precedence.

---

## Process inheritance

If you set a variable in a terminal session, **child processes** see it unless the app clears the environment. **Parent processes** do not see changes made in children.

---

## Security note

Environment variables can leak in:

- crash dumps, logs, CI output
- `printenv` in support tickets (redact secrets)

Treat API tokens like passwords: **prefer secret managers** over long-lived env in shared machines.
