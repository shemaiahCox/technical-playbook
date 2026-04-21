# Permissions: Unix and Windows

## Why permissions exist

Operating systems restrict **who can read, write, or execute** files and traverse directories. This limits blast radius when accounts are compromised.

---

## Unix-style permissions (Linux, macOS, WSL)

### Subjects and objects

- **Files and directories** have an **owner** user and a **group**.
- Three permission triplets: **user (u)**, **group (g)**, **others (o)**.
- Three bits each: **read (r)**, **write (w)**, **execute (x)**.

For **directories**, **execute** means *permission to enter/list contents* (depending on other bits); `r` on a directory allows listing names; `w` allows creating/deleting entries.

### `ls -l` example

```text
-rw-r--r--  1 alice dev  1024  Jan 1 10:00 app.js
drwxr-xr-x  2 alice dev  4096  Jan 1 10:00 src
```

Interpretation:

- `app.js`: owner read/write; group read; others read.
- `src` directory: owner rwx; group rx; others rx.

### Numeric modes (octal)

Each triplet is a 3-bit number:

- `r=4`, `w=2`, `x=1` → add per slot.

Examples:

- `755` = `rwxr-xr-x` (common for scripts/binaries).
- `644` = `rw-r--r--` (common data file).
- `600` = `rw-------` (owner-only; sensitive files like SSH private keys).

### Core commands

```bash
chmod u+x script.sh        # add execute for user
chmod 755 bin/tool         # set exact mode
chmod -R go-w assets/      # recursive: remove group/other write
chown user:group file      # change owner (often needs sudo)
chgrp group file
umask                      # default mask for new files (shell setting)
```

### sudo

**`sudo`** runs a command as another user (often root).

- Prefer **specific** privilege: installing packages, binding low ports, editing system files.
- **Avoid** `chmod 777` “to make it work”—that rarely fixes root causes and invites abuse.

### SSH keys (quick sanity)

```bash
chmod 700 ~/.ssh
chmod 600 ~/.ssh/id_ed25519
chmod 644 ~/.ssh/id_ed25519.pub
```

---

## Windows ACLs (overview)

Windows uses **Access Control Lists (ACLs)** with **users and groups** and granular rights (read, write, execute, delete, etc.), not the compact `rwx` model.

### Built-in tools

- **GUI:** File → Properties → Security.
- **CLI:** `icacls` is the modern replacement for many `cacls` scenarios.

Examples (read carefully before running; paths matter):

```powershell
icacls "C:\path\to\folder"
icacls "C:\path\to\file" /grant UserName:(R,W)
```

Elevation (Run as Administrator) is often required for system paths.

### Execution restrictions

- **SmartScreen**, **AppLocker**, **Defender** can block unknown binaries.
- **PowerShell execution policy** governs scripts—not the same as file ACLs.

---

## Practical debugging

| Problem | Checks |
|---------|--------|
| Permission denied on Unix | `ls -l`; parent directory `x`; SELinux/AppArmor context (advanced) |
| Cannot delete file | Writable directory? sticky bit? immutable attr? |
| Works locally, fails in CI | Different user; umask; container root vs non-root |
| Works on Windows, fails on Linux | Line endings, case sensitivity, path differences |

---

## Agent safety

Before a command changes permissions widely:

- Confirm **path** (no accidental `/` or `C:\`).
- Prefer **least privilege** (narrow `chmod`/`icacls`).
- Avoid recursive `chmod` on `$HOME` or system roots without an explicit backup plan.
