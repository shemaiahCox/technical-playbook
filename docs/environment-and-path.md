# Environment variables and PATH

## What is an environment variable?

A **name=value** pair inherited by child processes. Operating systems copy the environment when a program starts; shells let you read and set values for the current session—and sometimes persist them.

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

### Bash / zsh

```bash
printenv              # all variables
printenv PATH
echo "$PATH"
env | grep NODE
```

### PowerShell

```powershell
Get-ChildItem Env:
$env:PATH
$env:PATH -split ';'    # Windows: show entries as list
```

### Windows CMD (legacy)

```cmd
set
echo %PATH%
```

---

## What `PATH` is

`PATH` is a **search path**: a **separator-delimited list of directories** the OS searches (in order) when you type a command name without a full path.

- **Linux/macOS:** separator `:` (colon), e.g. `/usr/local/bin:/usr/bin:...`
- **Windows:** separator `;` (semicolon), e.g. `C:\Windows\System32;C:\Program Files\nodejs`

**First match wins.** If two `node.exe` exist on `PATH`, the earlier directory is used.

---

## How executables are found

1. If you run `C:\Program Files\nodejs\node.exe`, no search is needed.
2. If you run `node`, the shell asks the OS: **walk PATH left-to-right** and test `node` / `node.exe` depending on platform rules (Windows PATHEXT such as `.EXE`, `.CMD`, `.BAT`, `.PS1` for PowerShell scripts in some contexts).

Use:

- `which node` (many Unix shells)
- `command -v node` (POSIX; tells you what shell would run)
- PowerShell: `Get-Command node`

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
