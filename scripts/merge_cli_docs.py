"""Merge per-topic docs into command-line-tooling.md with demoted headings and link fixes."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

ORDER = [
    "agent-setup-and-troubleshooting-commands.md",
    "stdin-stdout-stderr-and-redirection.md",
    "shells-bash-vs-powershell.md",
    "environment-and-path.md",
    "permissions-unix-and-windows.md",
    "git-workflow-and-troubleshooting.md",
    "package-managers.md",
    "compilers-transpilers-and-languages.md",
    "curl-and-http-cli.md",
    "scheduling-crons-and-tasks.md",
    "cli-text-editors.md",
    "bash-scripting.md",
    "extras-ssh-jq-processes-security.md",
    "command-reference-cheatsheet.md",
]


def github_anchor(title: str) -> str:
    """Approximate GitHub GFM heading slug."""
    s = title.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s


def demote_headings(lines: list[str]) -> list[str]:
    """Prepend one # so H1->H2, H2->H3, etc."""
    out = []
    for line in lines:
        if re.match(r"^#+\s", line):
            out.append("#" + line)
        else:
            out.append(line)
    return out


def main() -> None:
    # Build link map from filename -> anchor of first H1
    file_to_anchor: dict[str, str] = {}
    for name in ORDER:
        text = (DOCS / name).read_text(encoding="utf-8")
        first = text.splitlines()[0] if text else ""
        m = re.match(r"^#\s+(.+)$", first)
        title = m.group(1).strip() if m else name.replace(".md", "")
        file_to_anchor[name] = github_anchor(title)
        file_to_anchor[name.replace(".md", "")] = file_to_anchor[name]

    chunks: list[str] = []
    toc_lines = ["# Command-line tooling playbook\n", "\n"]
    toc_lines.append(
        "Study and reference material for shells, streams, Git, packages, HTTP, scheduling, "
        "compilers, SSH, Docker, and cheatsheets—in **one file** with a table of contents. "
        "See also [Software engineering](software-engineering.md), "
        "[Servers and networking](servers-and-networking.md), "
        "[Database design](database-design.md).\n\n"
    )
    toc_lines.append("## Table of contents\n\n")

    for name in ORDER:
        path = DOCS / name
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        if not lines:
            continue
        m = re.match(r"^#\s+(.+)$", lines[0])
        sec_title = m.group(1).strip() if m else name
        anchor = file_to_anchor[name]
        toc_lines.append(f"- [{sec_title}](#{anchor})\n")

        body_lines = lines[1:]
        # Drop leading --- or blank after title
        while body_lines and not body_lines[0].strip():
            body_lines.pop(0)
        while body_lines and body_lines[0].strip() == "---":
            body_lines.pop(0)
            while body_lines and not body_lines[0].strip():
                body_lines.pop(0)

        body = "\n".join(demote_headings(body_lines))
        # Fix .md links to in-file anchors
        for fname, ach in file_to_anchor.items():
            if not fname.endswith(".md"):
                continue
            body = body.replace(f"]({fname})", f"](#{ach})")
            body = body.replace(f"]({fname.lower()})", f"](#{ach})")

        chunks.append(f"## {sec_title}\n\n{body}\n\n---\n\n")

    toc = "".join(toc_lines) + "\n"
    out_path = DOCS / "command-line-tooling.md"
    out_path.write_text(toc + "".join(chunks), encoding="utf-8")
    print(f"Wrote {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
