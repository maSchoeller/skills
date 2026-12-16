# Dokumente (HTML → PDF)

Der Skill liefert druckfertiges HTML mit festen Seitenformaten. Den PDF-Export übernimmt Claude Code selbst. Getestet ist der Weg über Chrome/Edge headless:
`chrome --headless=new --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf=out.pdf http://localhost:PORT/datei.html`
Die Vorlagen laden Sarabun lokal über `../elkw-fonts.css` (Ordner `fonts/` mitkopieren). Trotzdem über `http://` aufrufen (nicht `file://`), damit Chrome die Schriftdateien sicher lädt; `--virtual-time-budget` wartet auf die Schrift.

## Formatvorlagen

Die Vorlagen sind Format-Gerüste mit Platzhaltertext (Dachzeile, Titel, Absender …). Inhalte kommen aus dem Auftrag; Bausteine weglassen oder wiederholen, nicht neu gestalten.

| Datei | Format | Geeignet für | Aufbau-Vorbild |
|---|---|---|---|
| `doc-a4.html` | A4 hoch, fließend, mehrseitig | Infoblatt, Bericht, Konzept, Einladung mit viel Text | Briefbogen-Vorlage (Satzspiegel, Kopf) |
| `doc-a5.html` | A5 hoch, Vorder-/Rückseite | Flyer, Einladung, Programmzettel | Moodboard #04 (Titel), #01 (Rückseite) |
| `doc-dinlang.html` | DIN lang, 6 Seiten Wickelfalz auf A4 quer | Faltblatt, Gottesdienstplan, Angebotsübersicht | Moodboard-Prinzipien |
| `doc-poster.html` | A3 hoch (Standard) oder A4 quer | Plakat, Aushang | Moodboard #04 |

Alle binden `../elkw-fonts.css` (Sarabun lokal), `../elkw-tokens.css` (Farbwelt, offizielle Farben) und `../elkw-print.css` (Druckbausteine) ein. Beim Ausliefern diese Dateien, den Ordner `fonts/` und das Logo mitkopieren.

Die Stile „klassisch“ und „nahbar“ betreffen Bildschirm-Oberflächen. Drucksachen folgen immer dem Moodboard-Vokabular unten; nur die Farbwelt wird gewählt.

## Seitenformate und Satzspiegel

- **A4 fließend:** `@page { size: A4; margin: 25mm 20mm 25mm 25mm }` (Briefbogen: links 25, rechts 20, unten 25 mm). Seite 1 Kopf ab 16 mm: Logo links (x 23 mm, Höhe 15 mm ≈ 65 mm breit), senkrechter Balken 2,5 × 15 mm in der Akzentfarbe bei x 141,5 mm, daneben Absender (Light/SemiBold). Fließtext beginnt bei 48 mm. Fußzeile über `@page`-Randfelder (`@bottom-left` Absender, `@bottom-right` „Seite X von Y“), 7,5 pt.
- **Feste Blätter** (A5, DIN lang, Plakat): `@page { size: …; margin: 0 }`, jedes Blatt eine `<section class="sheet">` mit fester Breite/Höhe, Inhalte absolut in mm positioniert. Innenränder 8–10 mm (A5/DIN lang), 14–16 mm (A3).
- **Ein Seitenformat pro Datei.** Chrome ignoriert benannte `@page`-Formate. Bei der Plakatvorlage die passende `@page`-Zeile aktivieren und nur das zugehörige Blatt behalten.
- **DIN lang Wickelfalz:** Außenseite `[5 Einklapper 97 | 6 Rückseite 100 | 1 Titel 100]`, Innenseite `[2 100 | 3 100 | 4 Einklapper 97]` mm.
- **Beschnitt** für die Druckerei: Format um 3 mm je Seite vergrößern (`size: 154mm 216mm` bei A5) und randabfallende Flächen/Fotos bis an die neue Kante führen. Nur auf Nachfrage; Standard ist Endformat für Büro-/Digitaldruck.

## Typografie Druck

| Rolle | Wert | Quelle |
|---|---|---|
| Fließtext | Sarabun Regular 10,5 pt, Zeilenabstand 1,45 (Brief: 1,1) | Briefbogen |
| Fließtext Flyer | Sarabun Light 8,5–11 pt | Moodboard #01 |
| Kopf/Absender | Sarabun Light 8–9 pt, Name SemiBold | Briefbogen |
| Fußzeile | 7,5 pt | Briefbogen |
| Dachzeile (Kicker) | Regular/Light, VERSALIEN, Sperrung 0,06 em | Moodboard #01/#04 |
| Titel | Bold/SemiBold, 22–46 pt je Format, Dunkelgrau `#474F60` oder auf Farbfläche weiß | Moodboard #04 |
| Zwischentitel | SemiBold 12–15 pt | – |
| Zitat | VERSALIEN, großes „ (Bold), Bibelstelle Light groß darunter | Moodboard #01 |
| Datum | Datumsblock (Akzentfarbe + Dunkelgrau), Ziffern Light | Moodboard #04 |

Linksbündig, Flattersatz, `hyphens: auto`, `lang="de"`.

## Farbe im Druck: Farbwelt

Pro Dokument **eine Farbwelt**: eine Farbe (Schmuckfarbe oder Violett) + Grau; das Logo bleibt unverändert.
- Farbwelt setzen: `<html class="elkw elkw-print" data-farbwelt="08">` (farbwelt.md). `--p-schmuck`/`--p-on-schmuck` kommen daraus (`--elkw-akzent`), inklusive Schriftfarbe laut Styleguide-Tabelle.
- Abstufungen nur in Styleguide-Stufen: `--elkw-akzent-80…10`, `--elkw-dunkelgrau-80…20` (Farbwelt violett: `--elkw-dunkelviolett-80…20`). Violett **nie** abstufen. `.bg-violett`/`.bg-dviolett` nur in der Farbwelt violett.
- Website/App und Druck eines Absenders nutzen dieselbe Farbwelt.

## Bausteine (`elkw-print.css`)

`.kicker` · `.quote` mit `.ref` · `.dateblock` (`.top` mit `.wd/.day/.mon`, `.bottom`) · Flächen `.bg-primary | .bg-action | .bg-light | .bg-schmuck | .bg-violett | .bg-dviolett | .bg-dgrau` · `.bar` (senkrechter Balken, absolut) · `.photo` (randloses Bild/Platzhalter) · `.infobox` · Tabellen nur mit waagerechten Linien (0,5 pt `#868686`, Kopf 1 pt schwarz) · `.small`, `.foot`.

## Kompositionsregeln (aus den Moodboards)

1. Weißer Grund, viel Weißraum. Farbe kommt als **Rechteckflächen**, nie als Hintergrund des ganzen Blatts (Ausnahme: Einklapper oder Rückseite als eine Fläche).
2. Fotos randlos als Rechtecke; Farbflächen und Fotos stoßen aneinander oder überlappen an einer Kante (Datumsblock an der Fotokante).
3. Gliederung durch senkrechte Balken (Grundfarbe oder Akzentfarbe), nicht durch Linienrahmen.
4. Bild-Marke unten rechts (Plakat, Flyer-Titel) oder über einer Bild-/Flächenkante; Bild-Wort-Marke auf Rückseiten/Kontaktfeldern oder im A4-Kopf links. Schutzzone ½ Kreisdurchmesser, Kreuz bleibt weiß.
5. Gemeindename als Textblock: Light-Zeile „Evangelische Kirchengemeinde“ + SemiBold-Zeile „Musterhausen“, linksbündig, ggf. dritte Zeile Light.
6. Höchstens drei Schriftgrößen pro Seite plus Kicker.

## Inhalte

- Echte Angaben (Datum, Uhrzeit, Ort, Ansprechperson, Anmeldung) vollständig und in deutscher Schreibweise: „Sonntag, 9. März 2026, 18 Uhr“, Telefonnummern gruppiert.
- Foto-Platzhalter sind graue `light`-Flächen mit Beschreibung. Vor dem Druck durch echte Fotos ersetzen; keine KI-Bilder oder Clipart vorschlagen, wenn keine Fotos vorliegen – Platzhalter beschriftet lassen.

## Prüfen nach dem Export

- Seitenmaß im PDF stimmt (A4 210 × 297, A5 148 × 210, DIN lang-Bogen 297 × 210, A3 297 × 420 mm).
- Eingebettete Schriften: Sarabun-Schnitte, keine Ersatzschrift (sonst Schrift nicht geladen → per http aufrufen, Wartezeit erhöhen).
- Kein Text abgeschnitten, keine leeren Folgeseiten, Seitenzahlen korrekt.
