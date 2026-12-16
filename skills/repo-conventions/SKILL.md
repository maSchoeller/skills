---
name: repo-conventions
description: >-
  Enforce Marvins verbindliche Regeln beim Anlegen, Klonen, Benennen und Initialisieren
  von Git- und GitHub-Repositories. Immer verwenden, wenn ein neues Projekt-Repository
  erstellt, ein fremdes Repo geklont oder ein lokaler Repo-Ordner angelegt wird – auch
  wenn der Nutzer auf Deutsch nur "neues Repo", "neues Projekt", "klonen" oder
  "GitHub-Repo anlegen" sagt.
---

# Repository-Konventionen (`repo-conventions`)

Diese Regeln gelten verbindlich beim Anlegen, Klonen und Initialisieren jedes Repositories auf diesem Rechner – unabhängig vom verwendeten KI-Tool (Antigravity, Claude Code, Codex/ChatGPT).

## 1. Speicherort (Pflicht)

| Repo-Typ | Zielpfad |
| --- | --- |
| **Eigene Repositories** (Account `maSchoeller`) | `C:\_Data\01_sourcecode\github\<repo-name>` |
| **Fremde / öffentliche Klone** (Referenz, OSS, fremde Orgs) | `C:\_Data\01_sourcecode\github_public\<repo-name>` |

**Verboten:** Repositories dürfen **niemals** direkt auf `C:\`, in `C:\Users\micro\`, in `C:\Users\micro\source\repos\`, auf dem `Desktop` oder in `Downloads` angelegt werden.

## 2. Namenskonvention (Pflicht)

- **Strikter `kebab-case`** (Regex: `^[a-z0-9]+(-[a-z0-9]+)*$`):
  - Nur Kleinbuchstaben (`a-z`), Ziffern (`0-9`) und Bindestriche (`-`).
  - Keine Großbuchstaben, keine Leerzeichen, keine Unterstriche (`_`).
  - Keine Umlaute oder Sonderzeichen (`ä` → `ae`, `ö` → `oe`, `ü` → `ue`, `ß` → `ss`).
  - Kurz, eindeutig und ohne Tippfehler (z. B. `mein-neues-projekt`, `churchtools-export-pfarrbuero`).
- **Identischer Name lokal & remote:** Der lokale Ordnername muss exakt dem GitHub-Repository-Namen entsprechen.
- Wenn der Nutzer einen Namen vorschlägt, der nicht den Regeln entspricht, automatisch die korrigierte `kebab-case`-Form vorschlagen und verwenden.

## 3. Standard-Setup für neue eigene Repositories

Bei jedem neuen eigenen Projekt-Repository folgende Schritte ausführen:

1. **Ordner anlegen & Git mit Branch `main` initialisieren:**
   ```powershell
   New-Item -ItemType Directory -Path "C:\_Data\01_sourcecode\github\<repo-name>"
   git -C "C:\_Data\01_sourcecode\github\<repo-name>" init -b main
   ```
2. **Basisdateien erstellen:**
   - `README.md` mit Projekttitel (`# <Projektname>`) und knapper Kurzbeschreibung.
   - Passende `.gitignore` für den gewählten Tech-Stack (mindestens OS-/IDE-Reste, `.env`, Build-Artefakte, `node_modules` / `bin` / `obj` / `.venv` je nach Stack).
3. **Initial-Commit erstellen:**
   ```powershell
   git -C "C:\_Data\01_sourcecode\github\<repo-name>" add README.md .gitignore
   git -C "C:\_Data\01_sourcecode\github\<repo-name>" commit -m "chore: initial repository setup"
   ```
4. **GitHub-Repository anlegen & pushen (Standard: `private`):**
   - Standardmäßig **immer `--private`** verwenden. `--public` nur setzen, wenn der Nutzer es ausdrücklich verlangt.
   ```powershell
   gh repo create maSchoeller/<repo-name> --private --source="C:\_Data\01_sourcecode\github\<repo-name>" --remote=origin --push
   ```

## 4. Fremde Repositories klonen

Fremde/öffentliche Repositories immer nach `C:\_Data\01_sourcecode\github_public\<repo-name>` klonen:

```powershell
git clone <url> "C:\_Data\01_sourcecode\github_public\<repo-name>"
```

## 5. Abschluss-Checkliste

Vor dem Fertigmelden kurz prüfen:
- [ ] Liegt im richtigen Basisordner (`github\` vs. `github_public\`)?
- [ ] Entspricht der Name striktem `kebab-case` (lokal = GitHub)?
- [ ] Ist der Default-Branch `main`?
- [ ] Sind `README.md` und `.gitignore` im Initial-Commit enthalten?
- [ ] Ist das GitHub-Repo `private` (sofern nicht explizit `public` gewünscht)?
