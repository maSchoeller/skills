# Komponentenkatalog

Die Bibliothek beschreibt, **wie** ELKW-Bausteine aussehen – nicht, **was** eine bestimmte Seite oder App enthält. Inhalte, Navigationspunkte, Bereiche und Texte kommen immer aus dem Auftrag, nie aus dem Skill.

- CSS: `assets/elkw-tokens.css` (Farben, Maße, Dichten) + `assets/elkw-components.css` (Bausteine); für Anwendungen `elkw-app.css`, für den Stil „nahbar“ zuletzt `elkw-nahbar.css`
- Live-Ansicht: `assets/components.html` (alle Bausteine mit Platzhaltertext; Farbwelt, Stil und Dichte umschaltbar)
- Quelle der Maße: gemessen auf www.elk-wue.de, sonst Styleguide/Moodboards. *App-Ergänzung* = im Original nicht vorhanden, für Anwendungen nötig und bewusst minimal.

Allgemein: Schrift Sarabun 18 px (Dichte „Arbeiten“: 16 px), Überschriften Bold, Text schwarz. Rahmen nur 1 px. Keine Schatten, Verläufe, Pills, Deko-Icons. Ecken über `--elkw-radius*` (eckig, oder 12/6/8 px mit `data-stil="gemeinde"` bzw. `"nahbar"`). Die Maße unten gelten für den Stil „klassisch“ in der Dichte „Lesen“; was der Stil „nahbar“ ändert, steht in look-and-feel.md, die kompakten Werte in elkw-tokens.css (`[data-dichte="arbeiten"]`).

---

## Layout

| Muster | Klasse | Maße |
|---|---|---|
| Container | `.elkw-container` | max. 1310 px, seitlich 1rem |
| Haupt + Seitenspalte | `.elkw-grid-main` | 2/3 + 1/3, Abstand 24 px; < 1024 px einspaltig |
| Raster 2/3/4 | `.elkw-grid-2/-3/-4` | 24 px (Kacheln 25 px); 4 → 2 → 1 Spalte |
| Textbreite | `.elkw-measure` | max. 75 Zeichen |
| Stapel | `.elkw-stack` | 1,5rem zwischen Elementen |

**Seite (Website):** Absenderzeile → Navigationsleiste → optional Einleitungsband → Inhalt im Raster → Fuß.
**Abschnitt ohne Fläche:** `.elkw-section` (3rem oben/unten, in Dichte „Arbeiten“ 1,5rem).

**Anwendung:** eigener App-Rahmen mit App-Leiste und Seitennavigation oder Navigationsleiste – siehe apps.md und `assets/app-components.html`.

## Kopf (zweigeteilt)

**Absenderzeile** `.elkw-brandbar` > `.elkw-brandbar__inner` – weiß, 16 px oben/unten. Links das **offizielle Logo unverändert** (`.elkw-brandbar__logo`, Bild-Wort-Marke mit schwarzem Text, Höhe 60 px, mobil 40 px; oder `.elkw-wordmark`). Rechts die Metanavigation `.elkw-meta` (0,8rem, schwarz) bzw. unter 1024 px der Burger.

**Navigationsleiste** `.elkw-header` > `.elkw-header__inner` – Vollfläche `primary` der Farbwelt. Darin die Hauptnavigation `.elkw-nav > ul`: weiß, 18 px Regular, 2rem Abstand, aktiver Punkt (`aria-current`) mit 1-px-Unterstrich.

**Untermenü** `.elkw-submenu` – bei Hover/Fokus; Fläche `primary`, Innenabstand 16 px, weiße Links 96 %, kein Schatten.

**Burger** `.elkw-burger` (< 1024 px, in der Absenderzeile) – schaltet `.elkw-nav.is-open`; die Navigation klappt in der farbigen Leiste auf, Untermenüs eingerückt. `aria-expanded` pflegen.

Warum zweigeteilt: Der Styleguide stellt das Logo „in der Regel auf Weiß“; so bleibt es unverändert, während die Farbwelt frei wählbar ist (farbwelt.md).

## Wortmarke

`.elkw-wordmark` mit offizieller `elkw-bildmarke.svg` + zwei Zeilen (`.l1` SemiBold, `.l2` Light). Proportionen aus der offiziellen Bild-Wort-Marke gemessen: Abstand ¼ Kreisdurchmesser, Schrift 0,262 × Durchmesser, Zeilenabstand 1,19, Textblock mittig. Steuerung über `--d` (Standard = Logohöhe). Schutzzone im Druck ½ Durchmesser; im Web-Header gilt wie im Original der 16-px-Abstand der Leiste.

## Flächen und Bänder

| Klasse | Fläche | Text |
|---|---|---|
| `.elkw-bg-0` | weiß | schwarz |
| `.elkw-bg-1` | primary (Trägerfarbe der Farbwelt) | weiß |
| `.elkw-bg-2` | light (Grau, in jeder Farbwelt gleich) | schwarz |
| `.elkw-bg-3` | dark (Dunkelgrau) | weiß |
| `.elkw-bg-4` | contrast (ruhige Stufe der Farbwelt) | schwarz |

**Band** `.elkw-band` – vollflächige Fläche, 4rem oben/unten, Inhalt im Container (Fließtext mit `.elkw-measure`).
**Einleitungsband** `.elkw-band--intro` auf `.elkw-bg-4` – zentriert, ein Leitsatz Bold (`.elkw-band__title`, 135 %, Farbe `--elkw-band-title`), darunter ein Satz. `.elkw-band__title` auch für Überschriften in normalen Bändern.
**Abschnittsüberschrift** `.elkw-section-title` – zentriert, H2, action.

## Buttons

Standardmäßig mit Pfeil rechts (Abstand 0,85rem; Hover: Pfeil 0,15rem nach rechts); wann ohne Pfeil, regelt apps.md. Padding 0,5rem 1,5rem (Dichte „Arbeiten“: 0,3rem 1rem), Regular, Ecken `--elkw-radius-btn`.

| Variante | Klasse | Aussehen | Einsatz |
|---|---|---|---|
| Standard | `.elkw-btn` | action, weiße Schrift | Hauptaktion, „Weiterlesen“ |
| Outline | `--outline` | transparent, 1 px primary, schwarze Schrift | Nebenaktion (so im Dialog des Originals) |
| Kontrast | `--contrast` | contrast-Fläche, schwarze Schrift | Einträge in Panels |
| Hell | `--light` | light-Fläche, 1 px schwarz | Verweislisten |
| Auf gleicher Fläche | `--on-same` | + 1 px weiß | Button auf primary-Fläche |
| Text *(App-Ergänzung)* | `--text` | ohne Fläche, action | tertiäre Aktionen, Zeilenaktionen |
| Volle Breite | `--block` | Pfeil ganz rechts | Listen |
| Ohne Pfeil *(App-Ergänzung)* | `--noarrow` | – | Aktionen, die nicht navigieren (Speichern, Filtern, Löschen) |
| Deaktiviert *(App-Ergänzung)* | `:disabled` | 50 % Deckkraft | – |

Gruppe: `.elkw-actions`. Pro Bereich nur ein Standard-Button.

## Links

`.elkw-link` (bzw. Links ohne Klasse im Inhalt) – Farbe action, 1-px-Linie unten, Hover gestrichelt. Navigationen sind ausgenommen.

## Bildkachel

`.elkw-tile` > `.elkw-photo` + `.elkw-tile__label` – Foto oben, unten Streifen primary mit weißem Text 120 %, Innenabstand 24/16 px, Höhe ~600 px (mobil 420 px). Als Einstiege in einem 4er-Raster.

## Card

`.elkw-card` – weiß, 1 px `#868686`, Ecken `--elkw-radius`.
- `.elkw-photo` oben im Format 3:2 (optional)
- `.elkw-card__body` Innenabstand 16/32 px; optional `.elkw-kicker`; `.elkw-card__title` Bold 135 %, schwarz
- `.elkw-card__footer` mit einem Button unten links (2rem Abstand)

Varianten: mit Bild (Teaser), ohne Bild (Listeneintrag, Suchergebnis), mit Dachzeile (Kategorie/Datum). In Anwendungen als Kachelansicht oder Ergebnisliste.

## Infobox und Panel

**Infobox** `.elkw-infobox` – weiß, 1 px primary, 2rem (Dichte „Arbeiten“: 1,25rem); Titel `.elkw-infobox__title` primary. Für Kontakt, Hinweise, Details, Erfolgsmeldungen.
**Panel** `.elkw-panel` – Fläche light, 18/32/32 px (Dichte „Arbeiten“: 12/20/20 px); Titel `.elkw-panel__title` action. Für Seitenspalte, Filter, Formulargruppen.
**Linkliste** `.elkw-linklist` – gestapelte Buttons in voller Breite (Kontrast- oder Hell-Variante), 1rem Abstand.

## Reiter

`.elkw-tabs` (role=tablist, Reiter `button role=tab aria-controls`, Inhalte `role=tabpanel`; Pfeiltasten, Pos1/Ende über `elkw-behaviors.js`) – Streifen light, inaktive Reiter ohne eigene Fläche in primary-Schrift, aktiver Reiter (`aria-selected="true"`) weiß, schwarz und SemiBold, 2 px Abstand. Für Ansichten (Liste/Kalender) oder Abschnitte.

## Aufklapp

`.elkw-accordion` > `details` > `summary` + `.elkw-accordion__content` – gemessen auf elk-wue.de: jedes Element 1 px schwarz umrandet (Ränder fallen zusammen), Kopfzeile weiß, 18 px Regular, Innenabstand 1,15rem, „+“ / „−“ rechts; Inhalt weiß, 2rem 1,15rem. Für FAQ, Detailgruppen, einklappbare Filter.

## Dialog (Pop-up)

`<dialog class="elkw-dialog">` – nach dem Einwilligungsdialog von elk-wue.de: Fläche `#D8D8D8`, 1 px Kante `#868686` (sonst verschwindet die Fläche auf dem Overlay), Innenabstand 18 px, max. 1100 px, Hintergrund `rgba(200,200,200,.7)`, kein Schatten. Titel `.elkw-dialog__title` Bold 120 % in primary, Text schwarz, Aktionen rechts (`.elkw-dialog__actions`): eine Standard-, sonst Outline-Buttons.
- `--bottom`: unten über volle Breite (Original, für Hinweise/Einwilligungen)
- `--center` *(App-Ergänzung)*: mittig, max. 640 px, für Rückfragen („Eintrag löschen?“)
Öffnen mit `showModal()`, Schließen mit `close()`; Fokus kehrt zum Auslöser zurück.

## Formular

- Feld `.elkw-field`: Label klein darüber, Hinweis/Fehlertext klein darunter.
- Eingaben: weiß, 1 px action, seitlich 1rem, 41 px hoch (Dichte „Arbeiten“: 36 px), Ecken `--elkw-radius-input`; Textarea 150 px; Checkbox/Radio in action.
- Fehler: `aria-invalid="true"` → roter Rand + 10 % rote Fläche; Text „Fehler: …“ (`.elkw-field-error`). Pflichtfeld: `.elkw-required` am Label (Stern) mit Legende „* Pflichtfeld“. Beides steht in `elkw-components.css`, funktioniert also auch auf Websites ohne `elkw-app.css`.
- Raster `.elkw-form-grid` (Spalten ab 14rem). Gruppen in `.elkw-panel`. Aktionen rechts: „Zurücksetzen“ (Hell, ohne Pfeil), „Absenden“ (Standard).

## Tabelle

`.elkw-table` in `.elkw-table-wrap` – 1 px `#CCCCCC`, Zellen 0,5rem, Kopf `#EEEEEE` Regular, linksbündig.
- `--stack`: unter 640 px Zeilen untereinander, erste Zelle fett, Kopf nur für Screenreader *(Mobil-Ergänzung)*.
- `--select` / `aria-selected="true"` *(App-Ergänzung)*: Hover `neutral-10`, Auswahl `light`.
- Status als Wort mit Quadrat in normaler Schrift (`.elkw-status`), keine farbigen Badges.

## Fuß

`.elkw-footer` – `__main`: primary, weiße Schrift 96 %, Spalten im Raster; `__legal`: light, schwarze Links (Impressum, Datenschutz, Barrierefreiheit).

## Foto

`.elkw-photo` – randlos, `object-fit: cover`, ohne Rahmen/Filter. Ohne Bild: light-Fläche mit kurzer Beschriftung als Platzhalter.

## Terminliste

`.elkw-eventlist` > `li` (Datumsblock + `.elkw-eventlist__body`) – Einträge untereinander, 1-px-Linie `--elkw-border` dazwischen. Datumsblock behält seine Breite (`flex: none`); kleine Variante `.elkw-dateblock--small`.

## Akzente der Farbwelt

Die Akzentfarbe tritt sparsam und flächig auf. In kräftigen Farbwelten ist sie zugleich Träger- und Buttonfarbe; Strukturflächen bleiben trotzdem grau.
- **Datumsblock** `.elkw-dateblock`: oben `--elkw-akzent` (Wochentag, Tag, Monat), darunter Dunkelgrau (`--elkw-dateblock-bottom`, Jahr), Ziffern Light (nach Moodboard #04).
- **Balken** `.elkw-bar`: senkrecht, 3 mm breit, `--elkw-akzent`, neben Titeln oder Abschnitten.
- **Dachzeile** `.elkw-kicker`: Versalien, 0,06em gesperrt, klein, Textfarbe. In Cards automatisch richtig verteilt (`.elkw-card__body > .elkw-kicker:first-child`).
- Flächen: `.elkw-bg-4` (contrast) und die Stufen `--elkw-akzent-80…10`.

## Druck

Druckbausteine (Zitat, Datumsblock, Farbflächen, Balken, Infokasten) in `assets/elkw-print.css`, Formate in documents.md.

## Neue Bedürfnisse

Fehlt ein Baustein, wird er aus vorhandenen **zusammengesetzt** (Fläche + Überschrift + Text + Button, Card + Tabelle, Panel + Formular), nicht neu gestaltet. Beispiele:
- Statusmeldung → `.elkw-alert` (apps.md); auf Infoseiten auch Infobox mit einem Satz
- Leerer Zustand → Satz + Standard-Button (in Anwendungen `.elkw-empty`)
- Seitenleiste mit Filtern → Panel + Formularfelder
- Kennzahl → `.elkw-stats` (Zahl + Beschriftung) oder Zahl im Fließtext; keine Kacheln mit Icons
- Ladezustand → Text „Wird geladen …“

## Bausteine für beide Stile (aus Entwurf „nahbar“)

| Baustein | Klasse | Zweck |
|---|---|---|
| Fläche | `.elkw-surface` | weißer Inhaltsblock (in Anwendungen statt loser Abschnitte) |
| Breites Raster | `.elkw-grid-wide` | Inhalt 1,6 : Seitenspalte 1 |
| Begrüßung | `.elkw-hello` | Dachzeile (Datum), H1 mit `<strong>` für den Namen, ein Satz Zusammenfassung, Aktionen rechts |
| Wort | `figure.elkw-word` mit `blockquote` + `figcaption` | Vers, Leitsatz, Zitat; Zitatstil der Moodboards auf contrast-Fläche |
| Person | `.elkw-avatar` (Initialen), `.elkw-people` + `.elkw-people__who` | Personen in Listen, Anfragen, Teams |
| Segmente | `.elkw-segments` mit `button[aria-pressed]` | schneller Filter mit 2–6 Optionen |
| Grundton | `.elkw-ground` | Abschnitt mit Farbwelt-Grundton (wirkt im Stil „nahbar“) |

## Barrierefreiheit (beide Stile)

- **Sprunglink** `.elkw-skiplink` als erstes Element im `body` („Zum Inhalt springen“ → `<main id="inhalt" tabindex="-1">`).
- **Fokus** `--elkw-focus` (schwarz), auf farbigen Flächen `--elkw-focus-on-color` (gelb), 2 px, 4 px Abstand – wie elk-wue.de.
- **`hidden`** blendet jeden Baustein aus (`.elkw [hidden]`).
- **Gestapelte Tabelle:** `data-label="Spaltenname"` an jede Zelle, dann zeigt `--stack` den Namen vor dem Wert. Tabellen mit Auswahlspalte besser horizontal scrollen lassen.
- **Trennlinien auf grauen Flächen:** `--elkw-line-on-light`.
- `.small` = kleiner Text, `.sr-only` = nur für Screenreader.
