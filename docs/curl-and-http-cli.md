# curl and HTTP from the command line

`curl` transfers data with URLs. It is the **de facto** way to script HTTP in docs and CI. Learn flags once; reuse forever.

**Streams reminder:** **stdout** is “normal output” (here: the response body); **stderr** is “extra messages” (here: progress, sometimes TLS debug). See [stdin, stdout, stderr](stdin-stdout-stderr-and-redirection.md) if those terms are new.

---

## Basic usage

```bash
curl https://api.example.com/health
```

By default, **`curl`** prints the **response body** to **stdout** (so you can pipe it to `jq` or save with `>`). Progress and some diagnostics go to **stderr**, which is why tutorials use **`curl -s`** (“silent”)—it quiets stderr so your terminal stays clean when piping.

**Why care?** If you run `curl … > out.json` and see errors on screen but a clean file, that is **stderr** still attached to the terminal while **stdout** went to the file.

---

## Useful flags

| Flag | Meaning |
|------|---------|
| `-i` | Include **response headers** in output |
| `-I` | **HEAD** request (headers only) |
| `-L` | Follow **redirects** |
| `-o file` | Save body to `file` |
| `-O` | Save to filename from URL |
| `-H "Name: value"` | Add/set header (repeat for multiple) |
| `-d 'key=value'` | POST body (default `Content-Type: application/x-www-form-urlencoded`) |
| `-X POST` | Set method (often optional when `-d` is used) |
| `-v` | Verbose (TLS handshake, redirects—debug) |
| `-s` | Silent (no progress) |
| `-S` | Show errors when silent |
| `-f` | Fail on HTTP error status (no body treated as success) |
| `--fail-with-body` | Newer curl: fail but still print body |

Combine common debugging:

```bash
curl -sS -i -L https://example.com
```

---

## POST JSON (common API pattern)

```bash
curl -sS -X POST https://api.example.com/items \
  -H "Content-Type: application/json" \
  -d '{"name":"demo"}'
```

Often add auth:

```bash
curl -sS -H "Authorization: Bearer $TOKEN" https://api.example.com/me
```

**Never paste real tokens** into chat logs or public repos.

---

## File uploads

**Multipart** (typical HTML forms):

```bash
curl -F "file=@./photo.jpg" https://example.com/upload
```

---

## TLS / certificates

Corporate proxies may require custom CA bundles:

```bash
curl --cacert corp-ca.pem https://internal/
```

`-k` / `--insecure` disables TLS verification—**only** for controlled debugging, never as default in scripts.

---

## Timeouts and retries

```bash
curl --connect-timeout 5 --max-time 30 --retry 2 https://example.com
```

---

## PowerShell alternatives (bash `curl` vs native cmdlets)

PowerShell can call **`curl.exe`** explicitly (the real curl binary on Windows) so behavior matches bash:

```powershell
curl.exe -sS https://api.example.com/health          # same idea as bash curl -sS
```

(`curl` alone in older PowerShell might alias to `Invoke-WebRequest`—use **`curl.exe`** when you want the same flags as Linux tutorials.)

Native cmdlets (**different** model—they return **.NET objects**, not raw bytes by default):

| Bash / `curl.exe` mental model | PowerShell cmdlet | Notes |
|--------------------------------|-------------------|--------|
| GET URL, body as text | `Invoke-WebRequest -Uri '...' -UseBasicParsing` | Access `.Content` for body |
| GET URL, parse JSON to objects | `Invoke-RestMethod -Uri '...' -Method Get` | **Automatic JSON parsing** |

Examples:

```powershell
# Rich response: status, headers, content
Invoke-WebRequest -Uri "https://api.example.com/health" -UseBasicParsing

# When the API returns JSON, this parses to PSCustomObject(s)
Invoke-RestMethod -Uri "https://api.example.com/health" -Method Get
```

**When to use which:** Prefer **`curl.exe`** when following **bash** docs or piping to **`jq`**. Prefer **`Invoke-RestMethod`** when you want **PowerShell objects** without parsing JSON yourself.

---

## Using curl with `jq`

Pipe JSON APIs to `jq` to extract fields—see [extras](extras-ssh-jq-processes-security.md).

---

## Safety when an agent “tests” endpoints

- Confirm **environment** (staging vs production).
- Avoid destructive verbs without explicit approval.
- Redact auth headers from terminal scrollback when possible.
