# Technical playbook

Study notes and cheat sheets for **command-line tooling**, **servers and networking**, **software engineering**, and **database design**. The material is organized into **four large Markdown files** under [`docs/`](docs/)—each has a **table of contents** and anchor links for quick jumps.

**Start here:** [`docs/README.md`](docs/README.md) (hub with learning paths).

## The four pillars

| Topic | Document |
|--------|----------|
| **Command-line** (Git, shells, PATH, HTTP, Docker, etc.) | [`docs/command-line-tooling.md`](docs/command-line-tooling.md) |
| **Servers and networking** | [`docs/servers-and-networking.md`](docs/servers-and-networking.md) |
| **Software engineering** (patterns, APIs, DSA, cross-language notes) | [`docs/software-engineering.md`](docs/software-engineering.md) |
| **Database design** (relational, NoSQL, vector search, security) | [`docs/database-design.md`](docs/database-design.md) |

## How to use this repo

Sections generally put a **quick reference** (table or list) first, then **deeper explanation** under headings—see [How sections are structured](docs/README.md#how-sections-are-structured) in the docs hub.

1. Open the pillar you need; use **Ctrl+F** or the **TOC** at the top of each file.
2. Prefer **understanding** over memorizing isolated commands—each section explains *why* where it matters.
3. When an **agent or script** proposes a command, validate shell, cwd, and whether the action is destructive or touches production.

## Agent workflow

**Agent workflow** means the **setup and troubleshooting commands** assistants often run (clone, install, build, test, logs)—see the opening sections of [`docs/command-line-tooling.md`](docs/command-line-tooling.md).

## Remote

`git@github.com:shemaiahCox/technical-playbook.git` (or HTTPS equivalent).
