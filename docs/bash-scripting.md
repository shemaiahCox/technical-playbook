# Bash scripting: patterns and safety

Shell scripts glue together CLI tools. Weak scripts become fragile automation—apply structure early.

---

## Shebang and strict mode

Start scripts with an interpreter path and enable common safeguards:

```bash
#!/usr/bin/env bash
set -euo pipefail
```

| Option | Effect |
|--------|--------|
| `-e` | Exit on first failing command (nuances with pipelines) |
| `-u` | Error on unset variables |
| `-o pipefail` | Pipeline fails if any stage fails |

**Note:** some commands *expect* non-zero (e.g. `grep` when no match). Handle explicitly:

```bash
grep -q pattern file || true
```

Or capture:

```bash
if grep -q pattern file; then
  echo "found"
fi
```

---

## Variables and quoting

```bash
name="Alice"
echo "Hello $name"
echo "Path is long: ${HOME}/projects"
readonly pi=3.14
```

**Always double-quote expansions** unless you intend word-splitting:

```bash
cp "$src" "$dst"
```

---

## Arguments

```bash
./script.sh arg1 "arg two"

echo "$1"    # first arg
echo "$#"    # count
echo "$@"    # all args as separate words
shift        # drop $1, renumber
```

---

## Conditionals and tests

```bash
if [[ -f "./config.json" ]]; then
  echo "config exists"
elif [[ -d "./backup" ]]; then
  echo "backup dir exists"
else
  echo "missing"
fi
```

Tests: `-f` file, `-d` directory, `-x` executable, `-z` empty string, string `=` / `!=`.

Arithmetic:

```bash
if (( count > 0 )); then
  echo "positive"
fi
```

---

## Loops

```bash
for f in *.txt; do
  echo "$f"
done

while read -r line; do
  echo "$line"
done < input.txt

# C-style
for ((i=0; i<5; i++)); do echo "$i"; done
```

---

## Functions

```bash
log() {
  local msg="$1"
  echo "[$(date -Is)] $msg"
}
```

Use `local` inside functions to avoid polluting globals.

---

## Subshells vs current shell

```bash
(cd /tmp && pwd)   # does not change cwd of parent
```

Grouping `{ ...; }` runs in current shell (no subshell for `cd` side effects).

---

## Exit codes

```bash
exit 0   # success to OS
exit 1   # generic error; use small integers for scripts
```

Callers (`cron`, CI) use exit codes for success/failure.

---

## Debugging

```bash
bash -x script.sh    # trace lines as executed
set -x               # enable trace mid-script
set +x               # disable
```

---

## Portability

- Prefer `[` tests carefully; `[[` is bash/ksh extension—fine if bash-only.
- Avoid GNU-specific flags if you target macOS BSD userland without GNU coreutils.

---

## Security

- Do not `eval` untrusted input.
- Quote variables passed to commands.
- `curl | bash` from the internet is convenient and risky—pin URLs, checksums, org policy.

---

## When not to use bash

For complex logic, **Python** or **Go** often yields clearer maintenance. Use bash where it **orchestrates** CLIs and files; use real languages for heavy data processing and typed logic.
