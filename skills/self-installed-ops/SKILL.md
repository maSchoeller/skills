---
name: self-installed-ops
description: >-
  Enforce Marvins verbindliche Betriebs- und Ablageregeln für selbst entwickelte
  Anwendungen, lokale MCP-Server, globale Skills und zentrale AI-Harness-Konfigurationen
  (Antigravity, Claude Code, Codex). Immer verwenden, wenn eine eigene App installiert/gebaut,
  ein lokaler MCP-Server eingerichtet/registriert, ein Skill installiert oder die globale
  AI-Konfiguration angepasst wird.
---

# Betriebs- & Ablageregeln (`self-installed-ops`)

Diese Regeln trennen strikt zwischen **Quellcode** und **Laufzeit/Installation** und stellen sicher, dass alle drei lokalen AI-Harnesses (**Antigravity**, **Claude Code**, **Codex**) auf derselben Single Source of Truth arbeiten.

## 1. Verbindliche Verzeichnisstruktur

| Kategorie | Verbindlicher Pfad | Hinweis |
|---|---|---|
| **Quellcode (eigene Repos)** | `C:\_Data\01_sourcecode\github\<kebab-case>` | Siehe Skill `repo-conventions` |
| **Quellcode (fremde Klone)** | `C:\_Data\01_sourcecode\github_public\<kebab-case>` | Siehe Skill `repo-conventions` |
| **Selbst installierte Apps** | `C:\Program Files (self-installed)\apps\<kebab-case>\` | Gebaute `.exe`/Binaries/Desktop-Tools (getrennt vom Repo!) |
| **Lokale MCP-Server** | `C:\Program Files (self-installed)\mcp\<kebab-case>\` | Gebaute MCP-Binaries, Python-Venvs oder Node-Runtimes |
| **Installierte Skills (alle)** | `C:\Users\micro\.agents\skills\<kebab-case>\` | Direkt gelesen von Antigravity & Codex; Junctions in `~/.claude/skills/` für Claude Code |
| **Quelle eigener Skills** | `C:\_Data\01_sourcecode\github\skills\skills\<kebab-case>\` | Versioniert in `maSchoeller/skills`, verteilt via `npx skills` |
| **Globale Regeln (Master)** | `C:\Users\micro\.agents\AGENTS.md` | Per Hardlink verknüpft nach `~/.claude/CLAUDE.md`, `~/.gemini/config/GEMINI.md`, `~/.codex/AGENTS.md` |
| **MCP-Konfiguration (Master)** | `C:\Users\micro\.agents\mcp.master.json` | Zentrale MCP-Definition; Sync auf alle 3 Harnesses über `ai-harness-manager` |

## 2. Verbote (Nie wieder Wildwuchs)

- **Keine** selbst gebauten Apps oder MCP-Server direkt unter `C:\` (z. B. kein `C:\blender_mcp`), in `C:\Users\micro\` (z. B. kein `C:\Users\micro\mcp-tools`) oder in `AppData` verstreuen.
- **Keine** manuellen Kopien von Skills nach `~/.claude/skills` oder `~/.agents/skills` – Skills immer über `npx skills` (bzw. bei eigenen Skills zuerst in `maSchoeller/skills` committen und dann per `npx skills` installieren).
- **Keine** einzelnen MCP-Server direkt in `.claude.json`, `mcp_config.json` oder `config.toml` pflegen – immer zentral in `C:\Users\micro\.agents\mcp.master.json` eintragen und über `ai-harness-manager` auf alle Harnesses synchronisieren.
- **Keine** Secrets, Tokens, Passwörter oder API-Keys in Git-Repositories oder Skills committen.

## 3. Standard-Ablauf: Neue eigene App oder lokalen MCP-Server ausrollen

1. **Entwickeln & Versionieren:** Im Repo unter `C:\_Data\01_sourcecode\github\<name>` (nach `repo-conventions`).
2. **Bauen / Veröffentlichen:** Release-Build bzw. Laufzeit-Artefakte in den Zielordner deployen:
   - App: `C:\Program Files (self-installed)\apps\<name>\`
   - MCP-Server: `C:\Program Files (self-installed)\mcp\<name>\`
3. **Falls MCP-Server:** Eintrag in `C:\Users\micro\.agents\mcp.master.json` ergänzen (mit absolutem Pfad auf `C:\Program Files (self-installed)\mcp\<name>\...`) und Sync über `ai-harness-manager` ausführen.
