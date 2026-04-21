# Compilers, transpilers, interpreters, and runtimes

This section builds a **mental model** so phrases like “build”, “bundle”, “compile”, and “target ES2019” map to real steps. Use it when you read CI logs or agent-proposed toolchain commands.

---

## Core concepts

### Source code → something runnable

Programs start as **human-readable source**. Getting to execution usually involves one or more of:

1. **Interpretation** — another program reads source (or bytecode) **at runtime** line-by-line or opcode-by-opcode.
2. **Compilation** — a **compiler** translates source **ahead of time** to machine code or an intermediate representation (IR).
3. **Transpilation** — a **source-to-source** transform (often high-level → another high-level language or older dialect).

Nothing stops a toolchain from combining all three (e.g. compile → bytecode → VM interprets).

### Interpreter (typical)

- Reads source or bytecode when the program runs.
- **Startup** may be fast; **peak** performance may lag compiled code unless a JIT exists.
- Examples: **CPython** (Python reference implementation), **Ruby MRI**, **bash** itself.

### Compiler (typical)

- Performs **static analysis**, **optimization**, and emits **object files** or native binaries.
- Often a separate **linking** step merges objects and libraries into one executable.
- Examples: **GCC/Clang** for C/C++, **Rust `rustc`**, **Go `go build`**, **Zig `zig build`**.

### Transpiler

- Input and output are both “language-level” source (or very near).
- Example: **TypeScript → JavaScript**, **Svelte → JS**, historical **CoffeeScript → JS**, some **CSS preprocessors**.
- Motivations: **new syntax on old runtimes**, gradual adoption, types (TypeScript) erased at emit time.

### JIT (just-in-time compilation)

- VM starts with interpretation, **hot code paths** get compiled at runtime.
- Examples: **V8** (Chrome/Node JavaScript), **JVM HotSpot**, **.NET CLR**.

### Bytecode + VM

- Compiler front end lowers source to **bytecode**; a **virtual machine** executes it.
- Examples: **Python `.pyc`** (implementation detail), **Java `.class` files**, **.NET IL** (Common Intermediate Language, stored in assemblies), **Ethereum EVM** (different domain).

---

## Build pipeline vocabulary

| Term | Meaning |
|------|---------|
| **AST** | Abstract syntax tree produced by parsing source |
| **IR / IL** | Intermediate language between front end and optimizer/back end |
| **Object file** | Compiled translation unit (`.o`/`.obj`) not yet linked |
| **Linker** | Combines objects + libraries, resolves symbols → final binary |
| **Static library** | Archive of objects (`.a`, `.lib`) linked at build time |
| **Dynamic/shared library** | Loaded at runtime (`.so`, `.dll`, `.dylib`) |
| **Symbol** | Named function/global; link errors mean “symbol missing/duplicate” |
| **ABI** | Binary interface between compiled units (calling conventions, struct layout) |

When builds fail with **undefined reference** / **unresolved external symbol**, think **linker** + missing `-l` library or wrong link order.

---

## Examples by category (compiled / ahead-of-time emphasis)

### Systems / native machine code (typical AOT to native)

| Language | Typical toolchain | Output notes |
|----------|-------------------|--------------|
| **C** | `gcc`, `clang` | `.exe`/ELF/Mach-O; minimal runtime |
| **C++** | `g++`, `clang++` | heavier runtime (exceptions, RTTI) |
| **Rust** | `cargo`, `rustc` | safe concurrency focus; LLVM backend |
| **Go** | `go build` | static binaries common; small runtime |
| **Zig** | `zig build` | C interop story; explicit control |
| **Swift** | `swiftc` | Apple-ecosystem heavy |
| **Fortran** | `gfortran` | numeric HPC legacy and present |
| **Haskell** | `ghc` | lazy functional; native codegen |

Minimal C example mental model:

```bash
clang -O2 -Wall main.c -o app
./app
```

### JVM languages (compile to JVM bytecode; JIT at runtime)

| Language | Typical commands | Notes |
|----------|------------------|-------|
| **Java** | `javac Main.java` → `java Main` | bytecode `.class`, JDK tools |
| **Kotlin** | `kotlinc`, Gradle `compileKotlin` | targets JVM, JS, Native (different backends) |
| **Scala** | `scalac`, sbt | JVM + other backends depending on project |

Bytecode is **not OS machine code**; it needs a **JVM**.

### .NET languages (compile to IL; JIT with CLR)

| Language | Typical commands | Notes |
|----------|------------------|-------|
| **C# / F# / VB.NET** | `dotnet build`, `dotnet run` | IL in assemblies (`.dll`/`.exe`), **CoreCLR** / **.NET** runtime |

`dotnet publish` can produce **framework-dependent** or **self-contained** outputs—read output folders carefully in CI.

### Native with explicit bytecode / custom VM

| Ecosystem | Notes |
|-----------|--------|
| **Lua** | Lightweight embeddable; `luac` optional bytecode; often embedded in games/servers |

---

## Transpiled / “compile to JS” (examples)

These usually target **JavaScript** (or WASM) for browsers/Node:

| Source | Tool | Target |
|--------|------|--------|
| **TypeScript** | `tsc`, **esbuild**, **swc** | JavaScript (types erased) |
| **Reason/ReScript** | respective compilers | JS |
| **Elm** | `elm make` | JS |
| **Svelte** | `svelte/compiler` via bundlers | JS |
| **JSX** | Babel/esbuild/swc | plain JS |

**Bundlers** (`webpack`, `vite`, `rollup`, `parcel`) merge modules **after** transpile; **minifiers** (`terser`, `esbuild`) shrink output for production.

---

## Interpreted (no separate compile step for typical dev workflow)

| Language | Notes |
|----------|--------|
| **Python** | `python script.py`; may write `.pyc` cache |
| **Ruby** | `ruby script.rb` |
| **PHP** | interpreted per request historically; **Opcache** in production |

**Important:** “Interpreted” does not mean “no compilation”—CPython compiles to bytecode internally; PHP may opcode-cache.

---

## Polyglot build patterns you will see in CI

- **Monorepo** with multiple `package.json`, `Cargo.toml`, `go.mod` in subfolders.
- **Code generation**: OpenAPI → client stubs, protobuf → language bindings.
- **Cross-compilation**: building Linux ARM binaries from macOS/x86 CI (Go/Rust strong here).

---

## What to log when a build fails (checklist)

1. **Which compiler/version** (`clang --version`, `rustc -V`, `node -v`).
2. **First error** in the log—often root cause; later errors can cascade.
3. **Linker vs compiler** message keywords.
4. **Feature flags** / target triple (Rust/Clang `--target`).
5. **Environment** differences: CI vs local `PATH`, `CC`, `CXX`, `PKG_CONFIG_PATH`.

---

## Relation to package managers

- **npm scripts** chain bundlers/transpilers.
- **Cargo** builds Rust crates deterministically from lockfile.
- **`cmake` / `meson`** orchestrate native multi-language builds.

Understanding **compile** vs **install** vs **publish** helps you read CI jobs:

- `go test` compiles test binaries temporarily.
- `dotnet pack` produces NuGet packages—different from `dotnet run`.

---

## Further topics worth short deep dives later

- **LLVM** as shared optimizer/backend (Clang, Rust, Swift overlap).
- **WASM** as portable compile target (Rust, Go, C++ → browsers/edge).
- **Profile-guided optimization (PGO)**, **LTO** (link-time optimization).
- **Sanitizers** (`-fsanitize=address`) for native memory bugs—CI integration patterns.
