# Shells: Bash vs PowerShell

**Beginner deep-dive:** If terms like **stdout** or **stderr** are new, read [stdin, stdout, stderr, and redirection](stdin-stdout-stderr-and-redirection.md) first—it explains *what* those streams are, *why* programs use them, and gives **bash and PowerShell** examples (pipes, `>`, `2>`).

## What is a shell?

A **shell** reads your typed commands, expands variables, finds programs, runs them, and wires **stdin** (standard input), **stdout** (standard output), and **stderr** (standard error). In short: **text flows in**, the program runs, **normal results print on stdout**, and **problems/warnings print on stderr** so you can separate “clean output” from “errors.” Your **terminal** (Windows Terminal, iTerm, etc.) is only the UI that displays those streams; the **shell** is the interpreter that parses what you type.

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

### Same tasks in PowerShell (Windows-native shell)

| Task | Bash (macOS/Linux/Git Bash) | PowerShell |
|------|------------------------------|------------|
| Where am I? | `pwd` | `Get-Location` or `pwd` (alias) |
| List files | `ls -la` | `Get-ChildItem` or `dir` / `ls` (aliases) |
| Change directory | `cd ~`, `cd ..` | `Set-Location ~`, `Set-Location ..` |
| Copy tree | `cp -r src dst` | `Copy-Item -Recurse src dst` |
| Move/rename | `mv a b` | `Move-Item a b` |
| Delete tree | `rm -rf dir` | `Remove-Item -Recurse -Force dir` |
| Find `node` on PATH | `command -v node` | `Get-Command node` |

Use this table when instructions only show one shell: **translate** the intent (list directory, copy recursive, etc.), not the spelling.

### Exit codes

- `0` = success; non-zero = failure (convention).
- Last command’s code: `echo $?` (bash) vs `$LASTEXITCODE` (PowerShell).

---

## PowerShell essentials

The block below is the **PowerShell** way to do what the bash section does above. On Windows you can also run **bash** via **Git Bash** or **WSL**—many tutorials assume bash; use the translation table when you are in PowerShell only.

### Profiles (PowerShell has no exact `.bashrc` twin)

PowerShell runs **profile scripts** on startup (paths differ for Current User vs All Users). **Bash equivalent:** editing `~/.bashrc` or `~/.zshrc`.

Check profile path:

```powershell
$PROFILE
```

Edit and reload:

```powershell
notepad $PROFILE
. $PROFILE
```

**Bash equivalent:** `nano ~/.bashrc` then `source ~/.bashrc`.

### Paths and navigation

```powershell
Get-Location       # bash: pwd
Set-Location ~     # bash: cd ~
Set-Location ..    # bash: cd ..
# "Previous directory" in bash is often `cd -`; in PS use: Set-Location (Get-Location -Stack)[0] after pushd, or simply cd again to the path you need
Get-ChildItem      # bash: ls
Copy-Item -Recurse -Path src -Destination dst   # bash: cp -r src dst
Remove-Item -Recurse -Force path   # bash: rm -rf path (destructive)
Get-Command node   # bash: command -v node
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

**Full tutorial with beginner explanations:** [stdin, stdout, stderr, and redirection](stdin-stdout-stderr-and-redirection.md).

**Summary:** **stdout** is “normal program output”; **stderr** is “errors/diagnostics.” **Pipes** send one command’s **stdout** to the next command’s **stdin**. **Redirection** sends stdout or stderr to a file or discards it.

| Concept | Bash | PowerShell |
|---------|------|------------|
| Pipe (text stream) | `cmd1 \| cmd2` | `cmd1 \| cmd2` (cmdlets may pass **objects**) |
| Redirect stdout to file (overwrite / append) | `>` / `>>` | `>` / `>>` for **native** `.exe` tools; cmdlets often use `Out-File` |
| Redirect stderr | `2> file`, merge `2>&1` | `2>` for native exes; cmdlet errors use `-ErrorAction` / `try` / `*>` in PS 7+ |
| Send stdout and stderr to one file | `2>&1 \| tee out.log` or `&> all.log` (bash) | Combine pipelines as needed; see PS docs |

### Minimal examples (same *idea*, two shells)

**Save a command’s normal output to a file**

```bash
# bash
npm run build > build.log 2>&1    # stdout+stderr in one log
```

```powershell
# PowerShell — native npm.cmd
npm run build *> build.log        # PS 7+: all streams to file (simple case)
```

**Chain: “count lines in a file”**

```bash
wc -l < myfile.txt
# or
cat myfile.txt | wc -l
```

```powershell
(Get-Content myfile.txt | Measure-Object -Line).Lines
```

PowerShell often emits **.NET objects**, not only raw text—`Format-Table`, `Select-Object`, `Where-Object` are common. **External tools** (`curl.exe`, `git`, `node`) behave closer to bash text pipes.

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
