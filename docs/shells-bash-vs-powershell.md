# Shells: Bash vs PowerShell

## What is a shell?

A **shell** reads your typed commands, expands variables, finds programs, runs them, and wires **stdin / stdout / stderr**. Your **terminal** (Windows Terminal, iTerm, etc.) is only the UI; the shell is the interpreter.

| Shell | Typical OS | Script extension | Notes |
|--------|------------|------------------|-------|
| **bash** | Linux, macOS, Git Bash on Windows | `.sh` | POSIX-like; ubiquitous in docs and CI |
| **zsh** | macOS default in many setups | `.sh`/`.zsh` | Often nicer UX; similar to bash for basics |
| **PowerShell** | Windows (also cross-platform pwsh) | `.ps1` | Object pipeline; different quoting rules |

When docs say “run in terminal,” **verify which shell** you are in:

- Bash/Zsh: prompt often `$`; `echo $SHELL`
- PowerShell: prompt often `PS C:\...>`; `$PSVersionTable`

---

## Why this matters for agents and scripts

- **Path separators:** Bash uses `/`; Windows accepts `\` but many tools accept `/` in PowerShell too.
- **Quoting:** In bash, **single quotes** are literal; **double quotes** allow `$` expansion. PowerShell uses **backticks** `` ` `` for escape *inside double-quoted strings*, and has distinct rules for `@' ... '@` (literal here-strings).
- **Environment variables:** bash: `$HOME`, `$PATH`. PowerShell: `$HOME`, `$env:PATH` (or `Get-ChildItem Env:`).

---

## Bash essentials

### Session vs persistent config

| File | When it runs |
|------|----------------|
| `~/.bashrc` | Interactive non-login shells (common on Linux) |
| `~/.bash_profile` or `~/.profile` | Login shells (varies by OS) |
| `~/.zshrc` | zsh interactive config |

After editing: `source ~/.bashrc` or open a new terminal.

### Quoting (bash)

```bash
echo $HOME           # expands
echo "$HOME"         # expands
echo '$HOME'         # literal $HOME
echo "It's fine"     # double quotes allow apostrophe inside
```

### Useful bash one-liners

```bash
pwd                  # current directory
cd -                 # previous directory
ls -la               # list all, long format
mkdir -p a/b/c       # parents as needed
cp -r src dst        # recursive copy
mv old new           # move/rename
rm -rf dir           # DANGER: recursive delete
which node           # where is node on PATH?
command -v node      # preferred POSIX way to find a command
```

### Exit codes

- `0` = success; non-zero = failure (convention).
- Last command’s code: `echo $?` (bash) vs `$LASTEXITCODE` (PowerShell).

---

## PowerShell essentials

### Profiles

Check profile path:

```powershell
$PROFILE
```

Edit and reload:

```powershell
notepad $PROFILE
. $PROFILE
```

### Paths and navigation

```powershell
Get-Location       # pwd equivalent
Set-Location ~     # home
Set-Location -     # previous (if supported; often pushd/popd pattern)
Get-ChildItem      # ls
Copy-Item -Recurse
Remove-Item -Recurse -Force  # destructive
Get-Command node   # where command resolves
```

### Quoting (PowerShell)

```powershell
$env:USERNAME
"The user is $env:USERNAME"
'Single quotes are literal'

# Literal multiline (here-string):
@"
Line 1
Line 2
"@
```

### Execution policy (scripts blocked)

Corporate machines may block `.ps1`. Understand *why* before bypassing:

```powershell
Get-ExecutionPolicy -List
```

Policies are a safety feature; signing scripts or scoped policies are better long-term fixes than `Unrestricted` everywhere.

---

## Pipelines and redirection (both worlds)

| Concept | Bash | PowerShell |
|---------|------|------------|
| Pipe stdout | `cmd1 \| cmd2` | `cmd1 \| cmd2` |
| Redirect stdout to file | `>` overwrite, `>>` append | `>` `>>` similar |
| stderr | `2>` | `2>` or error streams (more nuanced) |
| Combine streams | `2>&1` | `2>&1`works; prefer `*` stream cmdlets when needed |

PowerShell often emits **.NET objects**, not raw text—`Format-Table`, `Select-Object`, `Where-Object` are common.

---

## Interop on Windows

- **Git Bash** gives bash-like experience with Unix paths under `/c/Users/...`.
- **WSL** is a full Linux kernel—great for parity with Linux servers; paths differ (`/mnt/c/...`).
- **PowerShell** is first-class for Windows system administration.

**Rule of thumb:** Match the **deployment environment**. If you deploy to Linux, practice bash paths and tools; if you manage Windows servers, invest in PowerShell.

---

## Agent-mode checklist (before running a proposed command)

1. Which **shell** is the command written for?
2. Is the path **quoted** correctly for that shell?
3. Is the command **destructive** (`rm`, `Remove-Item`, `DROP`, `DELETE`, `format`)?
4. Does it require **elevation** (sudo / admin)?
5. Will it **mutate git state** or **remote** resources?
