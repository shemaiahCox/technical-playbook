# CLI text editors: Vim and Nano

Graphical editors are fine. On servers and in minimal environments you often have only a terminal—knowing **Nano** (easy) and **Vim** (ubiquitous) pays off.

---

## Nano

Beginner-friendly; shortcuts shown at bottom of screen.

| Action | Keys |
|--------|------|
| Save | `Ctrl+O` (write Out), confirm with Enter |
| Exit | `Ctrl+X` |
| Search | `Ctrl+W` |
| Cut line | `Ctrl+K` |
| Uncut/paste | `Ctrl+U` |
| Where am I | `Ctrl+C` (cursor position) |

Open file:

```bash
nano /path/to/file.txt
```

---

## Vim: modes

Vim is **modal**:

- **Normal** — navigate and run commands (default after open).
- **Insert** — type text (`i`, `a`, `o` to enter).
- **Visual** — select text (`v`, `V`, `Ctrl+v` block).

Press **`Esc`** to return to Normal.

### Survival commands

| Goal | Command |
|------|---------|
| Insert at cursor | `i` |
| Insert after cursor | `a` |
| New line below / above | `o` / `O` |
| Save | `:w` |
| Quit | `:q` |
| Save and quit | `:wq` or `ZZ` |
| Quit without save | `:q!` |
| Delete line | `dd` |
| Undo | `u` |
| Redo | `Ctrl+r` |
| Go to line N | `NG` or `:N` |
| Search | `/pattern` then `n` / `N` for next/prev |
| Find/replace | `:%s/old/new/g` |

### Copy/paste (Vim terms: yank/put)

| Action | Command |
|--------|---------|
| Yank line | `yy` |
| Paste after | `p` |
| Paste before | `P` |

### Why Vim matters

- Often the **default** editor on servers (`git rebase -i`, emergency `kubectl edit`, etc.).
- Once muscle memory exists, very fast for navigation.

### Exiting Vim jokes exist because

People land in Normal mode and type literal characters. Remember: **`Esc`**, then **`:wq`** to save, **`:q!`** to bail out.

---

## Choosing an editor for Git

```bash
git config --global core.editor "nano"
# or: vim, code --wait, etc.
```

`--wait` is important for GUI editors so Git blocks until you close the file.

---

## Others (brief)

- **emacs**: extensible; steeper curve; powerful for Lisp-centric workflows.
- **Helix / kakoune**: modal alternatives worth exploring if you like modal editing.

---

## Agent note

If an automated workflow opens Vim unexpectedly, look for:

- `git` invoking default editor,
- `crontab -e`,
- `sudoedit` with `EDITOR=vim`.

Set `EDITOR`/`VISUAL` to a non-interactive flow in automation where appropriate, or use `-m` flags / env vars tools support.
