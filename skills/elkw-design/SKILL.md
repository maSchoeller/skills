---
name: elkw-design
description: "Komponentenbibliothek im Corporate Design der Evangelischen Landeskirche in Württemberg (ELKW, ELK-WUE, Landeskirche) für Websites, Webanwendungen, WPF und Druck – in zwei Stilen (klassisch, nahbar): legt fest, wie Layout, Kopf, Navigation, Card, Button, Dialog/Pop-up, Drawer, Aufklapp, Reiter, Formular, Datentabelle, Status, Meldungen und Druckbausteine aussehen; Farbwelt aus genau einer Farbe (Schmuckfarbe oder Violett) plus Neutraltönen. Verwenden, sobald etwas im ELKW-Stil gestaltet, gebaut oder geprüft wird: Website, Webanwendung, Web-App, Verwaltungsoberfläche, Dashboard, Formular, WPF, XAML, Blazor, Flyer, Plakat, Faltblatt, Infoblatt, PDF – für Landeskirche, Kirchengemeinde, Kirchenbezirk oder kirchliche Einrichtung in Württemberg. Auch bei Sarabun, Hausfarbe, Violett, Schmuckfarbe, Farbwelt, Moodboard, ELKW-Logo, Styleguide, design.elk-wue.de. English: ELKW component library, branded website, web app, document."
metadata:
  version: "4.2.0"
  sources: "design.elk-wue.de (Styleguide März 2025, Moodboards, Briefbogen), www.elk-wue.de (Live-CSS, gemessen Oktober 2026); Farbmodell, App-Ebene und Stil „nahbar“ entschieden am 10.10.2026"
---

# ELKW Design – Komponentenbibliothek

Der Skill sagt, **wie** Bausteine im ELKW-Stil aussehen. **Was** gebaut wird – Seiten, Navigationspunkte, Bereiche, Texte, Funktionen – kommt allein aus dem Auftrag. Keine Inhalte, Menüpunkte oder Service-Links aus Beispielen übernehmen.

Grundsätze:
1. **Nichts dazuerfinden.** Nur Bausteine aus `references/components.md` und `references/apps.md`, Farben aus `references/farbwelt.md`. Keine Schatten, Verläufe, Pills, Badges, Toasts, Spinner, Deko-Icons. Fehlt etwas: aus vorhandenen Bausteinen zusammensetzen.
2. **Eine Farbe plus Neutraltöne.** Farbwelt = eine Schmuckfarbe (01–15) oder Violett. Keine zweite Zusatzfarbe. Standard: `01` Dunkelblau.
3. **Logo unverändert auf Weiß.** Kopf zweigeteilt: weiße Absender- bzw. App-Leiste mit offiziellem Logo, Farbe erst darunter.
4. **Zwei Stile, eine Bibliothek:** **klassisch** (sachlich, nah am Original) oder **nahbar** (warmer Farbwelt-Grundton, weiße Flächen, Rundungen, Light-Überschriften, persönliche Ansprache). Vergleich in look-and-feel.md.

Antworte in der Sprache der Nutzerin oder des Nutzers (meist Deutsch); Inhalte in deutscher Typografie.

## Ablauf

1. **Stil klären – vor dem Bauen fragen** (Websites und Anwendungen; bei Drucksachen nur die Farbwelt). Steht im Auftrag nicht eindeutig, ob die Oberfläche *klassisch* oder *nahbar* aussehen soll, frage mit dem AskUserQuestion-Tool nach (ohne dieses Tool: kurz im Text fragen und warten). Optionen:
   - **Klassisch** – sachlich, amtlich, nah an elk-wue.de; gut für Verwaltung, Formales, Landeskirche als Absender.
   - **Nahbar** – warm, modern, einladend; gut für Gemeinden, Ehrenamt, Angebote für Menschen.
   Im selben Schritt, falls offen, die Farbwelt erfragen (Vorschlag nach Thema; Standard 01 Dunkelblau). Nur bei reinen Prüf- oder Auskunftsfragen ohne Gestaltung nicht fragen. Wer nicht fragen kann (z. B. als Subagent ohne Rückkanal): Stil „nahbar“ für Angebote für Menschen, „klassisch“ für Verwaltung/Formales, Farbwelt nach Thema (keine Nähe zu Statusfarben: nicht 08, 12, 14, 15 für Anwendungen mit Status) – und die Wahl im Ergebnis begründen.
2. **Lesen:** immer `references/look-and-feel.md` und `references/farbwelt.md`. Dazu:
   | Ziel | Referenz | Galerie (Markup zum Übernehmen) |
   |---|---|---|
   | Website, Infoseite | `references/components.md` | `assets/components.html` |
   | Webanwendung, Verwaltung, Dashboard | `references/components.md` + `references/apps.md` | `assets/app-components.html` (inkl. Layout-Mustern) |
   | WPF / Blazor Hybrid | + `references/wpf.md` | `assets/wpf/` (fertige Themes + Starter) |
   | Dokument / PDF | `references/documents.md` | `assets/templates/doc-*.html` |
   | Logo, Farbwerte, Schrift | `references/brand-core.md` | `assets/logo/` |
3. **Einstellen** am `<html class="elkw">`: `data-farbwelt="01"`–`"15"`|`"violett"`; Stil `data-stil="nahbar"` (sonst klassisch; `"gemeinde"` = klassisch mit Rundungen); Anwendungen `data-dichte="arbeiten"`. Eigene Farbe: `python scripts/make-farbwelt.py <HEX>`.
4. **Bauen:** Reihenfolge der CSS: `elkw-fonts.css` (Schrift lokal, Ordner `fonts/` mitkopieren; alternativ Google Fonts) → `elkw-tokens.css` → `elkw-components.css` → `elkw-app.css` (Anwendungen) → `elkw-nahbar.css` (Stil nahbar) bzw. `elkw-print.css` (Druck). Verhalten (Toggle, Reiter, Segmente, Dialoge, Sprunglink): `assets/elkw-behaviors.js` am Ende des `body`. Logo aus `assets/logo/`. Dateien unverändert mitkopieren; Anpassungen nur über Variablen und eigene Anordnungs-CSS. Markup aus den Galerien übernehmen, Platzhalter durch Auftragsinhalte ersetzen.
5. **Prüfen:** Selbstprüfung aus look-and-feel.md; Web bei 1440 px und 375 px; Anwendungen zusätzlich Zustände, Tastatur, Fokusführung, ARIA (apps.md). Dokumente: PDF-Export macht Claude Code selbst (über `http://` laden, damit die Schrift eingebettet wird), dann Maße, Schriften, Umbrüche prüfen.

## Ressourcen

- `assets/components.html` – Basis-Bausteine; Umschalter für Farbwelt, Stil, Dichte.
- `assets/app-components.html` – App-Rahmen (Seitennavigation und Navigationsleiste), App-Bausteine, Layout-Muster; Umschalter für Farbwelt und Stil.
- `assets/elkw-tokens.css`, `assets/elkw-components.css`, `assets/elkw-app.css`, `assets/elkw-nahbar.css`, `assets/elkw-print.css` – Bibliothek.
- `assets/elkw-behaviors.js` – Tastatur und Verhalten der Bausteine (ohne Abhängigkeiten).
- `assets/elkw-fonts.css` + `assets/fonts/` – Sarabun lokal (SIL Open Font License).
- `assets/farbwelten.json` – alle Farbwelten mit Kontrastbericht.
- `assets/templates/` – Druck-Gerüste A4, A5, DIN lang, A3/A4 quer.
- `assets/logo/` – Bild-Marke, Bild-Wort-Marke (Text schwarz/weiß), Bild-Marke grau.
- `assets/wpf/` – WPF-Bibliothek (Farbwelten, Base, Controls, Stile, Logo als DrawingImage) und Starter-Projekt.
- `scripts/make-farbwelt.py` – Farbwelt erzeugen, Presets neu schreiben (`--write-presets`, `--write-wpf`).
