# skills

Persönliche Agent-Skills (SKILL.md-Format), verwaltet über die vendor-neutrale
[`skills` CLI](https://www.skills.sh) (`npx skills`). Funktioniert unverändert in
Claude Code, Codex, GitHub Copilot CLI, Cursor und ~70 weiteren Agents.

## Enthaltene Skills

| Skill | Zweck |
| --- | --- |
| [`elkw-design`](skills/elkw-design) | ELKW Corporate Design Komponentenbibliothek (Web, Apps, WPF, Druck – klassisch & nahbar) |
| [`churchtools`](skills/churchtools) | Zugriff auf die ChurchTools-REST-API der Ev. Verbundkirchengemeinde Dornstetten |
| [`personal-ui-brand`](skills/personal-ui-brand) | Persönliches UI-Brand-System für Web-Apps, SaaS, Marketing |
| [`ux-interface-design`](skills/ux-interface-design) | UX-Heuristiken für Desktop- und Web-Interfaces |
| [`repo-conventions`](skills/repo-conventions) | Verbindliche Regeln für Speicherort, Namenskonvention (`kebab-case`) und Setup neuer Git-/GitHub-Repos |
| [`self-installed-ops`](skills/self-installed-ops) | Verbindliche Ablage- & Betriebsregeln für selbst installierte Apps, lokale MCP-Server, Skills & zentrale Harness-Configs |

`archive/` enthält Altlasten (z. B. das alte VS-Code-Insiders-Prompt-File), die
nicht mehr aktiv genutzt werden, aber nicht verloren gehen sollen.

## Installation

Voraussetzung: Node.js (für `npx`).

**Alle Skills, in alle unterstützten Agents (global):**

```bash
npx skills@latest add . -g -a claude-code -a codex -a github-copilot
```

**Einzelnen Skill installieren:**

```bash
npx skills@latest add . --skill elkw-app-ui -g -a claude-code
```

**Nach einem Push zu GitHub** (sobald das Repo remote liegt) läuft die
Installation stattdessen über den Repo-Namen statt `.`:

```bash
npx skills@latest add <owner>/skills -g -a claude-code -a codex -a github-copilot
```

## Verwaltung

```bash
npx skills@latest list -g       # installierte Skills anzeigen
npx skills@latest update -g     # auf neueste Version bringen
npx skills@latest remove <name> -g
```

## Regel

Skills werden **ausschließlich über die `skills`-CLI** installiert oder
entfernt — keine manuellen Kopien nach `~/.agents/skills`, `~/.claude/skills`
o.ä., keine zusätzlichen Marketplace-Plugins in Copilot/VS Code. Neue eigene
Skills werden hier im Repo unter `skills/<name>/` angelegt und committet,
bevor sie installiert werden.
