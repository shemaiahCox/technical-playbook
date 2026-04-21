# Package managers and language ecosystems

Package managers install **libraries, binaries, and tools**, record **versions**, and replay installs on another machine. They are not interchangeable across ecosystems—learn each ecosystem’s primary tool first.

---

## Node.js / JavaScript

### npm (bundled with Node)

| Command | Meaning |
|---------|---------|
| `npm init` | Create `package.json` |
| `npm install` | Install deps from `package.json` / lockfile |
| `npm install lodash` | Add runtime dep; updates `package.json` |
| `npm install -D eslint` | Dev dependency |
| `npm ci` | Clean install from lockfile (CI-friendly) |
| `npm run build` | Runs `build` script from `package.json` |
| `npx some-cli` | Run CLI without global install (downloads temporarily if needed) |

**Lockfiles:** `package-lock.json` (npm v5+). Commit it for apps; libraries may have different policies.

### yarn / pnpm

- **Yarn:** similar mental model; `yarn`, `yarn install`, lockfile `yarn.lock`.
- **pnpm:** disk-efficient via symlinks; `pnpm install`; `pnpm run`.

### Version managers for Node

Install specific Node versions per project:

- **nvm** (Unix/macOS), **nvm-windows**, **fnm**, **asdf** (multi-language).

Why: avoid “works on my machine” when CI uses Node 20 and you use 18.

---

## PHP: Composer

| Command | Meaning |
|---------|---------|
| `composer init` | Create `composer.json` |
| `composer require vendor/package` | Add dependency |
| `composer install` | Install from lock file |
| `composer update` | Update deps (changes `composer.lock`) |
| `composer dump-autoload` | Regenerate autoloader |

Files: `composer.json` (constraints), `composer.lock` (pinned versions—commit for apps).

---

## Python: pip, pipx, poetry, conda, uv

| Tool | Role |
|------|------|
| **pip** | Install packages from PyPI into current env |
| **venv** / **virtualenv** | Isolated Python environments (strongly recommended) |
| **pipx** | Install CLI tools in isolated envs (`pipx install black`) |
| **Poetry** | Project + lockfile workflow (`pyproject.toml`) |
| **conda** | Broader scientific packaging (binaries beyond pure Python) |
| **uv** | Fast resolver/installer (emerging Astral toolchain) |

Typical venv workflow:

```bash
python -m venv .venv
source .venv/bin/activate   # Unix
# Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

---

## Ruby: Bundler (`bundle`)

- `Gemfile` + `Gemfile.lock`.

---

## Rust: Cargo

- `cargo new`, `cargo build`, `cargo run`, `cargo test`.
- `Cargo.toml` manifests; `Cargo.lock` for apps (commit); libraries may vary.

---

## Java: Maven / Gradle

- **Maven:** `pom.xml`, `mvn clean install`.
- **Gradle:** `build.gradle` / Kotlin DSL, `./gradlew`.

---

## .NET: NuGet

- `dotnet restore`, `dotnet add package Name`.
- `PackageReference` in `.csproj`.

---

## System / OS package managers

| OS | Examples |
|----|----------|
| Debian/Ubuntu | `apt` |
| Fedora/RHEL | `dnf` / `yum` |
| macOS (common) | **Homebrew** (`brew`) |
| Windows | **winget**, **Chocolatey**, **Scoop** |

Use OS packages for **tools you want globally** (git, ffmpeg). Use language package managers for **project libraries** to avoid polluting the OS Python/Node.

---

## Containers vs package managers

- **Docker/OCI images** ship a filesystem snapshot. **Still** often use `apt`, `apk`, etc. inside the Dockerfile to build layers.
- Prefer **multi-stage builds** to keep runtime images small.

---

## Security hygiene

- Review `package.json`/`composer.json` changes in PRs.
- Run **`npm audit` / `composer audit`** (noise vs signal—triaged).
- Pin versions for production apps; understand **supply chain** risks.

---

## Quick decision tree

1. **Is this dep for one project?** Use that language’s project-local install (venv, `node_modules`, Composer in project).
2. **CLI tool you use everywhere?** Consider global install or `pipx`/`npx` style isolation.
3. **Reproducible servers?** Lockfiles + pinned base image + documented build steps.
