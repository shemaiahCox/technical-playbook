# Agent workflow: setup and troubleshooting commands

When people say **“agent workflow”** in a coding context, they often mean **the concrete commands an automated assistant runs** to **stand up** a project and **unblock** failures. This page lists those patterns so you can read a proposed command and know **what phase** it is in, **what it mutates**, and **what to try next** when something breaks.

It is not about the agent’s prose—it is about the **CLI vocabulary** agents reuse across repos.

**Beginner foundation:** When a log says “writing to stdout” or you see `2>&1`, read [stdin, stdout, stderr, and redirection](stdin-stdout-stderr-and-redirection.md) (**bash and PowerShell** examples).

---

## Phase map (typical order)

Agents and humans usually work in this rough sequence. Troubleshooting often **loops back** to an earlier phase (for example, fix Node version → reinstall deps → rerun build).

```mermaid
flowchart LR
  clone[Clone_or_open_repo]
  context[Context_checks]
  deps[Install_dependencies]
  env[Environment_and_secrets]
  build[Build_or_compile]
  test[Tests_and_lint]
  run[Run_app_or_scripts]
  deploy[Deploy_or_CI_optional]

  clone --> context --> deps --> env --> build --> test --> run
  test --> deploy
```

---

## 1. Repository and workspace setup

**Goal:** Get source on disk and know **where** you are working.

| Intent | Typical commands |
|--------|-------------------|
| Clone | `git clone <url>`, `cd repo` |
| Current branch / sync | `git status`, `git branch -vv`, `git fetch`, `git pull` |
| Inspect repo | `ls` / `Get-ChildItem`, `git log -5 --oneline` |
| Submodules (if used) | `git submodule update --init --recursive` |

**Watch for:** wrong directory (`cwd`), detached HEAD, diverged branch, missing remote.

---

## 2. “What machine is this?” context checks

**Goal:** Match the toolchain to **what the project expects** (README, `.nvmrc`, `engines` in `package.json`, `Dockerfile`, CI YAML).

| Intent | Typical commands |
|--------|-------------------|
| OS / kernel | `uname -a` (Unix), `ver` (CMD), `[System.Environment]::OSVersion` (PS) |
| Shell | `echo $SHELL`, `$PSVersionTable` |
| Architecture | `uname -m`, Windows: `[Environment]::Is64BitOperatingSystem` |
| Current path | `pwd`, `Get-Location` |
| Tool versions | `node -v`, `npm -v`, `python --version`, `docker --version`, `git --version` |
| Where a tool resolves | `command -v node`, `Get-Command node` |

**Watch for:** multiple installs of the same tool; **PATH order** picking the wrong binary (see [environment-and-path.md](environment-and-path.md)).

---

## 3. Dependency installation (language-specific)

**Goal:** Install libraries and tools the project lists—**locally** unless docs say global.

| Stack | Typical commands | Signals in repo |
|-------|------------------|-----------------|
| Node / JS | `npm install`, `npm ci`, `pnpm install`, `yarn` | `package.json`, lockfile |
| Python | `python -m venv .venv`, `pip install -r requirements.txt`, `pip install -e .` | `requirements.txt`, `pyproject.toml` |
| PHP | `composer install` | `composer.json` / `composer.lock` |
| Rust | `cargo build` (also fetches deps) | `Cargo.toml` |
| .NET | `dotnet restore`, `dotnet build` | `.csproj`, `Directory.Build.props` |
| Go | `go mod download`, `go build ./...` | `go.mod` |

**Watch for:** lockfile present → prefer **`npm ci`** over **`npm install`** in CI; Python **venv** not activated; **wrong language version**.

---

## 4. Environment and configuration

**Goal:** Non-secret and secret config loaded the way the app expects.

| Intent | Typical commands / locations |
|--------|-----------------------------|
| Example env file | Copy `.env.example` → `.env` (never commit real secrets) |
| Show env (filtered) | `printenv`, `Get-ChildItem Env:` |
| PATH prepend (session) | `export PATH=...` (bash), `$env:PATH = ...` (PS) |

**Watch for:** missing `DATABASE_URL`, wrong `NODE_ENV`, feature flags only documented in README.

---

## 5. Build, code generation, bundles

**Goal:** Produce runnable artifacts or type-checked output.

| Intent | Typical commands |
|--------|-------------------|
| Scripted build | `npm run build`, `pnpm run build`, `yarn build` |
| Monorepo | `pnpm -r build`, `nx build`, `turbo run build` (varies) |
| Native | `make`, `cmake --build`, `meson compile`, `cargo build --release` |
| Transpile only | `tsc`, `esbuild`, `swc` (often via npm script) |

**Watch for:** first error in log (often root cause), **out-of-memory** in CI, **wrong Node** for native addons.

---

## 6. Tests, lint, typecheck (quality gates)

**Goal:** Fail fast with **actionable** output.

| Intent | Typical commands |
|--------|-------------------|
| Tests | `npm test`, `pytest`, `cargo test`, `dotnet test`, `go test ./...` |
| Lint | `npm run lint`, `ruff check`, `eslint`, `cargo clippy` |
| Types | `npm run typecheck`, `tsc --noEmit`, `mypy`, `pyright` |

**Verbose / debug flags:** `npm test -- --verbose`, `pytest -vv`, `cargo test -- --nocapture`.

---

## 7. Run the application or script

**Goal:** Start the thing you are trying to fix.

| Intent | Typical commands |
|--------|-------------------|
| Dev server | `npm run dev`, `pnpm dev`, `vite`, `next dev` |
| Single file | `node script.js`, `python main.py` |
| Containers | `docker compose up --build`, `docker run ...` |
| Background | `nohup ... &` (Unix), Windows: services / scheduled tasks |

**Watch for:** port already in use → find process (`ss -lntp`, `Get-NetTCPConnection`, etc.).

---

## 8. Troubleshooting commands agents reach for first

These do not “fix” everything—they **narrow** the problem.

### A. Re-run with more visibility

| Situation | Command pattern |
|-----------|-------------------|
| npm noise | `npm run xxx -- --verbose` or `npm_config_loglevel=verbose` |
| Node internals | `NODE_DEBUG=module` or `node --trace-warnings` (targeted) |
| curl API | `curl -v` or `curl -i` |
| Build steps | add `--verbose` / `--debug` per tool (`cargo build -vv`, etc.) |

### B. “What failed?” logs

| Situation | Command / location |
|-----------|---------------------|
| Last git operation | `git status`, `git diff` |
| Container | `docker logs -f <name>`, `docker compose logs -f` |
| Systemd (Linux) | `journalctl -u service -e` |
| Recent file | `tail -n 200 app.log` |

### C. Resource and permission errors

| Symptom | Checks |
|---------|--------|
| EACCES / Permission denied | file mode `ls -l`, directory must be writable for install |
| Port in use | `ss`, `lsof`, PowerShell `Get-NetTCPConnection -LocalPort 3000` |
| Disk full | `df -h`, `Get-PSDrive` |
| OOM / killed | `dmesg` / host logs, CI job memory limits |

### D. Network and TLS

| Symptom | Checks |
|---------|--------|
| TLS / proxy | `curl -v`, verify `HTTP(S)_PROXY`, corporate CA |
| DNS | `dig`, `nslookup` |
| Registry | `npm ping`, `docker pull hello-world` |

### E. Git recovery (agent-safe habits)

| Problem | Safer move |
|---------|------------|
| Bad merge state | `git status`, resolve files, `git merge --continue` / `git rebase --abort` |
| Lost commit | `git reflog` |
| Undo last commit (keep changes) | `git reset --soft HEAD~1` |

Avoid **`git push --force`** unless you understand shared-branch rules; prefer `git push --force-with-lease`.

---

## 9. How to read an agent’s “next command”

Use this quick parse:

1. **Mutates disk?** (`install`, `rm`, `docker system prune`, DB migrations)
2. **Mutates remote?** (`git push`, cloud CLI)
3. **Needs secrets?** (tokens in env—confirm scope)
4. **Needs elevation?** (`sudo`, admin PowerShell)
5. **Irreversible?** ( destructive deletes, production DB)

If any **yes** is uncomfortable, pause and narrow scope (dry-run flags, staging environment, backup).

---

## Related docs in this repo

- Git details: [git-workflow-and-troubleshooting.md](git-workflow-and-troubleshooting.md)
- PATH / env: [environment-and-path.md](environment-and-path.md)
- Package managers: [package-managers.md](package-managers.md)
- Quick command list: [command-reference-cheatsheet.md](command-reference-cheatsheet.md)
