# Technical playbook (documentation hub)

Four **pillar documents** cover command-line work, networking, software engineering, and databases. Each file has its **own table of contents**—scroll or use in-file anchor links.

## Pillar index

| Pillar | File | What is inside |
|--------|------|----------------|
| **Command-line** | [command-line-tooling.md](command-line-tooling.md) | Agent setup flows, stdin/stdout, bash vs PowerShell, PATH, Git, packages, compilers, `curl`, cron, editors, permissions, bash scripting, SSH/jq/Docker, cheatsheet |
| **Servers and networking** | [servers-and-networking.md](servers-and-networking.md) | TCP/IP, DNS, HTTP, TLS, SSH, firewalls, proxies/LB, cloud, CDN, WAF/DDoS (survey) |
| **Software engineering** | [software-engineering.md](software-engineering.md) | Paradigms, SOLID, patterns, architecture, REST/SOAP/OData/GraphQL/gRPC, testing, CI/CD, security (OWASP), cross-language gotchas (Python/JS/PHP/C#), DSA, observability |
| **Database design** | [database-design.md](database-design.md) | Relational design, normalization, indexes, ACID, replication, CAP (nuanced), SQL vs NoSQL, OLTP/OLAP, **vector DBs / embeddings**, security (SQLi, least privilege) |

## Suggested study order

1. [command-line-tooling.md](command-line-tooling.md)—skills you use every day in a terminal.
2. [servers-and-networking.md](servers-and-networking.md)—how traffic reaches your app.
3. [database-design.md](database-design.md)—data modeling and storage tradeoffs.
4. [software-engineering.md](software-engineering.md)—breadth for larger system and interview topics.

## Cross-links

- **Security** is split: network edge in **servers**, app/supply-chain in **software engineering**, SQL/access control in **database**, CLI habits in **command-line** (checklist).
- **TLS** appears in **servers**; **secrets in `.env`** in **command-line**.

Repository root: [README.md](../README.md).
