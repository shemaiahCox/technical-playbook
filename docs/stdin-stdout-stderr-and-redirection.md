# Standard streams: stdin, stdout, stderr (and why they matter)

This page explains **standard input and output** in plain language, with **bash** and **PowerShell** examples side by side. Read this once and every mention of “pipe to stdout” or “redirect stderr” will make sense.

**Related:** [shells-bash-vs-powershell.md](shells-bash-vs-powershell.md) (shell basics), [command-reference-cheatsheet.md](command-reference-cheatsheet.md) (quick tables).

---

## The idea in one sentence

Almost every command-line program is designed to read **text in**, do something, and write **text out**. The operating system wires three default “pipes” for that—**stdin**, **stdout**, and **stderr**—so programs can be **chained** and **logged** without each program knowing about your terminal or files.

---

## What are stdin, stdout, and stderr?

| Stream | Name | Number (Unix) | Typical content |
|--------|------|----------------|-----------------|
| **Standard input** | **stdin** | 0 | Data the program **reads** (keyboard, file, or another program’s output) |
| **Standard output** | **stdout** | 1 | Normal, “successful” **print** output (results, text, JSON bodies) |
| **Standard error** | **stderr** | 2 | **Errors, warnings, debug traces**—meant to be separate from normal output |

**Why separate stdout and stderr?**

- You can **save a clean result** to a file (`program > out.txt`) while **errors still appear on screen** (stderr), so you don’t mix “good data” with “something went wrong.”
- In scripts, you can **detect failure** (non-zero exit code + stderr) while still capturing stdout for parsing.
- Tools like **`curl`** send the **downloaded body** to stdout but **progress or TLS chatter** to stderr—so piping `curl … | jq` works without junk in the pipe.

**stdin** is “where typing goes” when a program waits for input, or “the upstream pipe” when you use `|` .

---

## Mental model: your terminal is not “the program”

- The **terminal window** displays what programs write to stdout/stderr and sends your keystrokes to stdin when a program asks for input.
- **Redirection** (`>`, `2>`) and **pipes** (`|`) change **where** those streams go—file, another program, or nowhere—without changing the program’s logic.

```text
You type keys ──────────► stdin  ──►  program  ──► stdout ──► terminal (or file, or next command)
                              │                      │
                              │                      └──► stderr ──► terminal (often same window, different stream)
```

---

## Examples: stdout (stream 1)

### Bash

```bash
echo "hello"              # writes "hello\n" to stdout
echo "hello" > greeting.txt   # redirect stdout to file (overwrite)
echo "world" >> greeting.txt  # append to file
cat greeting.txt          # reads file, writes contents to stdout
```

**Why use `>`?** To capture build logs, save API responses, or silence output: `npm run build > build.log`.

### PowerShell

```powershell
Write-Output "hello"     # stdout (often same as implied output)
"hello"                   # in expression mode, also prints to host/output pipeline
"hello" | Out-File -FilePath greeting.txt -Encoding utf8   # file write (see note below)
Add-Content -Path greeting.txt -Value "world"               # append
Get-Content greeting.txt     # reads file; sends to pipeline (often displayed as text)
```

**Note:** PowerShell uses **objects** in pipelines more than raw bytes. For “Unix-like” redirection of **native** programs (Node, `curl.exe`), **`>`** in PowerShell can still work similarly to bash for **external** executables. For **cmdlets**, people often use `Out-File`, `Set-Content`, or piping to files by design.

---

## Examples: stderr (stream 2)

### Bash

Many programs print errors to stderr so they don’t corrupt data meant for piping.

```bash
# Run a command and send only stderr to a file, keep stdout on screen
some-command 2> errors.log

# Merge stderr into stdout so both go to the same pipe/file
some-command 2>&1

# Send both to a file
some-command &> all.log        # bash: both streams
```

**Why `2>`?** In Unix shells, `2` is the file descriptor for stderr; `1` is stdout. `2>&1` means “make stderr go wherever stdout goes.”

### PowerShell

```powershell
# External programs (e.g. curl.exe) often respect stderr
curl.exe -s https://bad.url 2> err.txt

# Stream redirection idiom exists; combining streams is possible but cmdlet-heavy
```

For **native Windows** commands, behavior matches the C runtime’s stderr concept; with **cmdlets**, errors are often **PowerShell errors** (different mechanism), which is why advanced scripts use `try/catch` or `-ErrorAction`.

---

## Examples: pipes (stdout → stdin)

**Why use a pipe?** So the **output of program A** becomes the **input of program B** without a temporary file.

### Bash

```bash
cat data.txt | wc -l           # line count of file via stdin
curl -s https://api.example.com/users | jq '.[0].name'
grep ERROR app.log | tail -n 5
```

Here `|` connects **stdout of left** to **stdin of right**.

### PowerShell

```powershell
Get-Content data.txt | Measure-Object -Line
Invoke-RestMethod ... | Select-Object -ExpandProperty name   # objects, not only text
curl.exe -s https://example.com | Select-String "ok"
```

**Beginner trap:** PowerShell cmdlets emit **objects**; `Select-Object` filters properties. **External** `.exe` tools behave more like bash text pipes.

---

## Examples: stdin explicitly

### Bash

```bash
# Feed a string as stdin to `wc`
echo "hello world" | wc -w

# Here-string as stdin
wc -l < bigfile.txt
```

### PowerShell

```powershell
"hello world" | ForEach-Object { $_.Length }
Get-Content bigfile.txt | Measure-Object -Line
```

---

## curl and stdout/stderr (practical)

From [curl-and-http-cli.md](curl-and-http-cli.md):

- Default: **response body → stdout**, progress → **stderr**.
- So: `curl -s url` (`-s` silent) hides progress on stderr; body still goes to stdout—ideal for `curl -s url | jq`.

---

## Quick reference table (bash vs PowerShell)

| Goal | Bash | PowerShell (typical) |
|------|------|----------------------|
| Print to stdout | `echo`, `printf` | `Write-Output`, or bare string |
| Redirect stdout to file | `>` `>>` | `>` for native exes; cmdlets: `Out-File`, `Add-Content` |
| Redirect stderr only | `2>` | `2>` for native exes |
| Pipe one command into the next | Vertical bar between commands | Same character; **cmdlets** may pass **objects**, not only text |
| Discard stdout | `>/dev/null` | `$null` redirection: `> $null` |
| Discard stderr | `2>/dev/null` | `2>$null` (native) |

---

## Why master this as a beginner?

1. **Reading tutorials** that say “prints to stdout” or “merge stderr” will be clear.
2. **Debugging:** you’ll know whether to log a file, run with `-v`, or grep stderr.
3. **CI/CD:** logs are often **stdout/stderr capture**; exit codes + stderr explain failures.
4. **Agents** often chain commands; knowing streams prevents accidental **empty pipes** (silently wrong) or **mixed error+data** files.

---

## Further reading

- POSIX shell redirection: your platform’s `bash` manual, section **REDIRECTION**.
- PowerShell: `Get-Help about_Redirection` (if available on your system).
