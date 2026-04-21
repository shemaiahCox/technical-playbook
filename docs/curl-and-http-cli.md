# curl and HTTP from the command line

`curl` transfers data with URLs. It is the **de facto** way to script HTTP in docs and CI. Learn flags once; reuse forever.

---

## Basic usage

```bash
curl https://api.example.com/health
```

Default: **GET**, write response body to **stdout**, progress meter to **stderr**.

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

## PowerShell alternatives

- **`Invoke-WebRequest`** (`iwr`) — rich object output.
- **`Invoke-RestMethod`** — parses JSON/XML when appropriate.

Example:

```powershell
Invoke-RestMethod -Uri "https://api.example.com/health" -Method Get
```

---

## Using curl with `jq`

Pipe JSON APIs to `jq` to extract fields—see [extras](extras-ssh-jq-processes-security.md).

---

## Safety when an agent “tests” endpoints

- Confirm **environment** (staging vs production).
- Avoid destructive verbs without explicit approval.
- Redact auth headers from terminal scrollback when possible.
