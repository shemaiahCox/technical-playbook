# Technical playbook (command line and dev tooling)

Study notes and cheat sheets for CLI workflows, Git, shells, tooling, and build pipelines. Use this repo when you need **predictable commands**, **terminology**, and **mental models** so automation (or an agent) does not feel like a black box.

**Agent workflow** here means the **setup and troubleshooting commands** those tools typically use (clone, install dependencies, build, test, verbose reruns, logs)—not the chat UI. Start with [docs/agent-setup-and-troubleshooting-commands.md](docs/agent-setup-and-troubleshooting-commands.md).

## How to use this repo

1. **Skim the index** below and open the topic you need.
2. **Prefer understanding over memorization**: each doc explains *why* before listing commands.
3. **When an agent proposes a command**, cross-check: *what directory am I in?*, *destructive?*, *which shell?*, *does this need elevation?*

## Table of contents

| Topic | File |
|--------|------|
| **Agent setup & troubleshooting commands** | [docs/agent-setup-and-troubleshooting-commands.md](docs/agent-setup-and-troubleshooting-commands.md) |
| **Stdin, stdout, stderr, pipes** (beginner-friendly + bash / PowerShell) | [docs/stdin-stdout-stderr-and-redirection.md](docs/stdin-stdout-stderr-and-redirection.md) |
| Shells (Bash vs PowerShell), quoting, profiles | [docs/shells-bash-vs-powershell.md](docs/shells-bash-vs-powershell.md) |
| Environment variables and `PATH` | [docs/environment-and-path.md](docs/environment-and-path.md) |
| Git: workflow and troubleshooting | [docs/git-workflow-and-troubleshooting.md](docs/git-workflow-and-troubleshooting.md) |
| Package managers (npm, Composer, pip, etc.) | [docs/package-managers.md](docs/package-managers.md) |
| `curl` and HTTP from the CLI | [docs/curl-and-http-cli.md](docs/curl-and-http-cli.md) |
| Scheduling: cron and Windows Task Scheduler | [docs/scheduling-crons-and-tasks.md](docs/scheduling-crons-and-tasks.md) |
| CLI text editors (Vim, Nano) | [docs/cli-text-editors.md](docs/cli-text-editors.md) |
| File permissions (Unix and Windows overview) | [docs/permissions-unix-and-windows.md](docs/permissions-unix-and-windows.md) |
| Bash scripting (patterns and safety) | [docs/bash-scripting.md](docs/bash-scripting.md) |
| Compilers, transpilers, interpreters, build basics | [docs/compilers-transpilers-and-languages.md](docs/compilers-transpilers-and-languages.md) |
| SSH, `jq`, process tools, security hygiene | [docs/extras-ssh-jq-processes-security.md](docs/extras-ssh-jq-processes-security.md) |
| Dense command quick reference | [docs/command-reference-cheatsheet.md](docs/command-reference-cheatsheet.md) |

## Study order (suggested)

1. **Agent setup/troubleshooting command map** (fast orientation to what “clone → install → build → test → debug” looks like).
2. **Standard streams** ([stdin/stdout/stderr](docs/stdin-stdout-stderr-and-redirection.md)) so logs, pipes, and `2>&1` make sense.
3. **Shells** + **environment / `PATH`** ([guide](docs/shells-bash-vs-powershell.md), [PATH](docs/environment-and-path.md))—*where* commands resolve and *where* output goes.
4. Permissions + editors (you will edit files and hit “access denied”).
5. Git (version control for everything below).
6. Package managers + compilers/transpilers (how code becomes runnable).
7. Scheduling, `curl`, extras (operational skills).

## Remote

This repository is intended to track `git@github.com:shemaiahCox/technical-playbook.git` (or HTTPS equivalent).
