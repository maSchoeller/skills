# Look & Feel: Grundsätze und Selbstprüfung

**Grundsatz: Nichts dazuerfinden.** Es soll aussehen und sich anfühlen wie die Medien der Landeskirche. Jedes Gestaltungsmittel muss sich auf components.md, apps.md, farbwelt.md, brand-core.md oder das Druck-Vokabular unten zurückführen lassen. Was dort nicht steht, wird weggelassen oder aus vorhandenen Bausteinen zusammengesetzt, nicht neu erfunden.

**Grundsatz: Bibliothek, kein Produkt.** Der Skill legt fest, wie Bausteine aussehen. Inhalte, Navigationspunkte, Seitenbereiche, Service-Links oder Absender kommen aus dem Auftrag. Nie Inhalte aus Beispielen oder Vorlagen übernehmen („Kontakt“, „Gemeindefinder“, „Spenden“ usw.), wenn der Auftrag sie nicht verlangt.

## Zwei Stile

Beide Stile nutzen dieselben Farbwelten, dieselbe Schrift und dieselben Bausteine. Sie unterscheiden sich in der Haltung. **Vor dem Bauen klären, welcher gewünscht ist** (SKILL.md).

| | **klassisch** (Standard) | **nahbar** (`data-stil="nahbar"` + `elkw-nahbar.css`) |
|---|---|---|
| Wirkung | sachlich, amtlich, nah am Original elk-wue.de | warm, modern, einladend |
| Grundfläche | Weiß; Struktur in neutralem Grau | Grundton = Farbwelt 10 %; weiße Flächen darauf |
| Ecken | eckig (oder `data-stil="gemeinde"`: 12/6/8 px) | 12/6/8 px (Gemeindebaukasten) |
| Linien | 1 px um Cards, Tabellen mit Gitter | kaum Rahmen, Tabellen nur waagerechte Haarlinien |
| Überschriften | Bold | groß in Light, Betonung SemiBold (wie die Wortmarke) |
| Kennzahlen | Zahl Bold auf Grau | Zahl Light in der Farbwelt auf Weiß |
| Navigation (App) | aktiver Punkt mit Akzentbalken | aktiver Punkt weich hinterlegt |
| Ton (Vorschlag) | sachlich | persönlich: Begrüßung, Zusammenfassung in einem Satz |
| Passt zu | Verwaltung, Formalem, Landeskirche als Absender | Gemeinden, Ehrenamt, Angeboten für Menschen |

Der Stil steuert die Gestaltung; Texte und Ansprache kommen aus dem Auftrag. Sollen beide Stile mit demselben Markup laufen, eine Ansprache wählen, die zu beiden passt (z. B. „Willkommen bei …“ plus ein Satz Zusammenfassung).

Gemeinsam bleibt: eine Farbe + Neutraltöne, Sarabun, offizielles Logo auf Weiß, keine Schatten, keine Verläufe, Status als Wort.

## Was es im Original nicht gibt

| Element | Befund | Regel |
|---|---|---|
| Schatten | Karten, Kacheln, Buttons, Menüs, Dialog: keine (nur Buchcover-Bilder). | Keine Schatten. Dialoge grenzen sich mit 1 px `#868686` ab. |
| Verläufe | Im ELKW-Theme keine. | Keine Verläufe. |
| Rahmen | Nur 1 px: `#868686` (Card), primary (Infobox, Outline-Button), schwarz (Hell-Button, Aufklapp), action (Eingabefeld), `#CCCCCC` (Tabelle); in Anwendungen zusätzlich Grau `#D8DBDE` für Trenner; im Stil „nahbar“ statt der Grautöne Abstufungen der Farbwelt. | Nur diese. |
| Rundungen | 0 (Landeskirche) oder 12/6/8 px (Gemeinde, Stil „nahbar“). | Nur über `--elkw-radius*`. Keine Pills. |
| Bewegung | Übergang 0,3 s für Farbe/Fläche beim Hover, Pfeil rückt 0,15rem. | Keine Einblend-, Gleit- oder Parallax-Effekte. |
| Icons | Pfeil im Button, +/− im Aufklapp, Burger, Lupe bei Suche; in Anwendungen zusätzlich Sortierpfeile, Häkchen in Schritten, × zum Schließen. | Keine Deko-Icons, Emojis, Icon-Kacheln. |
| Badges, Chips, Toasts, Spinner | Kommen nicht vor. | Status als Wort + Quadrat, Meldung als Alert-Box (`.elkw-alert`), Laden als Text. Kennzahlen nur mit `.elkw-stats` (Zahl + Beschriftung, ohne Icons). Schnellfilter nur mit `.elkw-segments`. |
| Zusatzfarben | Eine Farbe je Gestaltung (farbwelt.md). | Keine zweite Zusatzfarbe. Statusfarben (Rot, Orange, Dunkelgrün) nur in Anwendungen, nur als Quadrat/Balken, immer mit Wort. |
| Transparenz | Nur Dialog-Hintergrund und Fehlerfläche. | Sonst deckend (Ausnahme: deaktivierte Buttons 50 %). |
| Schrift | Nur Sarabun. | Keine Zweitschrift, kein Verlaufs-/Outline-Text. |

## Druck-Vokabular (Moodboards, Styleguide, Briefbogen)

- Weißer Grund, viel Weißraum, linksbündiger Flattersatz.
- Flächige **Rechtecke** in der Farbe der Farbwelt samt Abstufungen und in Grundfarben; randlose Fotos stoßen an Farbflächen.
- **Senkrechte Balken** als Gliederung.
- **Dachzeile** in Versalien, Light/Regular, leicht gesperrt.
- **Titel** SemiBold/Bold in Dunkelgrau oder Schwarz; Zitat in Versalien mit großem „ und Quelle in Light.
- **Datumsblock**: Akzentfarbe oben, Dunkelgrau unten (Moodboard: Dunkelviolett), Ziffern Light.
- **Logo** unten rechts oder über einer Bild-/Flächenkante, Schutzzone ½ Kreisdurchmesser, Kreuz weiß, Kreis violett (grau nur auf ausdrücklichen Wunsch).

## Sprache und Ton

Sachlich, einladend, persönlich, ohne Werbe-Superlative. Deutsche Typografie: „…“, Halbgeviertstrich –, geschützte Leerzeichen (10&nbsp;Uhr, 4.&nbsp;Oktober), Datum „Sonntag, 9. März 2026, 18 Uhr“.

## Selbstprüfung vor dem Ausliefern

1. CSS durchsuchen: `box-shadow`, `gradient`, `filter`, `backdrop-filter`, `opacity`, `border-radius` ohne `--elkw-radius*`, Rahmen ≠ 1 px → entfernen (Ausnahmen nur wie oben).
2. Farbwerte außerhalb der Tokens? → durch Rolle ersetzen. Mehr als eine Farbe neben Grau? → auf eine reduzieren. Strukturflächen (Panels, Filter, Auswahl, Reiter) farbig? → klassisch: zurück auf Grau; nahbar: nur Abstufungen 10/20 % der eigenen Farbwelt.
3. Farbwelt über Selektoren überschrieben statt über `data-farbwelt` bzw. Variablen? → auf Variablen umstellen. Logo umgefärbt oder auf farbiger Fläche? → offizielles Logo auf Weiß.
4. Jedes Element ein Baustein aus components.md (oder daraus zusammengesetzt)?
5. Inhalte nur aus dem Auftrag, keine Beispieltexte oder -links aus dem Skill?
6. Sarabun geladen, Überschriften Bold (nahbar: große Überschriften Light, Betonung SemiBold), Text schwarz, Logo unverändert?
7. Web: bei 1440 px und 375 px ansehen, kein seitliches Scrollen, Tastaturfokus sichtbar. Anwendungen zusätzlich: Zustände (leer, laden, Fehler, Auswahl, deaktiviert) vorhanden, Tastaturbedienung und ARIA wie in apps.md.
