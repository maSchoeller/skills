# Farbwelt

## Modell (Entscheidung vom 10.10.2026)

Eine Farbwelt besteht aus **genau einer Farbe** – einer der 15 Schmuckfarben oder Violett – **plus neutralem Grau**. Es gibt keine zweite Zusatzfarbe. Mehr Ruhe entsteht durch Abstufungen derselben Farbe, nicht durch einen weiteren Farbton. Violett ist eine Farbwelt unter 16; das offizielle Logo bleibt unverändert (siehe Kopf).

**Standard:** `01 Dunkelblau`. Ruhig und sachlich, kontrastreich (Weiß 9,5:1 ohne Abdunklung) und ohne Konflikt mit Warn- und Fehlerfarben. Für Anwendungen und Verwaltung erste Wahl. Für Websites und Drucksachen die Farbwelt nach Thema und Zielgruppe wählen, wie es der Styleguide vorsieht.

## Zwei Arten von Farbwelten

| Art | Farbwelten | Navigationsleiste, Fuß, Buttons, Links | Farbe außerdem in |
|---|---|---|---|
| **kräftig** | 01, 02, 08, 09, 10, 14, 15 | die Farbe selbst (höchstens 10 % abgedunkelt, damit Weiß 4,5:1 erreicht) | Band, Akzente |
| **hell** | 03, 04, 05, 06, 07, 11, 12, 13 | Dunkelgrau (Grundfarbe) | Band, Akzente (Datumsblock, Balken, aktive Navigation) |
| **violett** | violett | Dunkelviolett (Leiste), Violett (Buttons, Links) | Band aus Dunkelviolett-Abstufungen |

Helle Farben werden nicht künstlich abgedunkelt: Das ergäbe trübe, erfundene Töne (aus Gelb würde Oliv).

## Rollen

| Variable | Rolle | Wechselt mit Farbwelt |
|---|---|---|
| `--elkw-primary` | Navigationsleiste, Fuß, Bildkachel-Streifen, Infobox-Rahmen, Dialogtitel | ja |
| `--elkw-action` | Buttons, Links, Abschnitts- und Panel-Titel, Feldrahmen, Checkboxen | ja |
| `--elkw-akzent` (+ `-80/-60/-40/-20/-10`) | Datumsblock, Balken, aktiver Navigationspunkt, „aktiv“-Status, Auswahl-Werkzeugleiste | ja |
| `--elkw-contrast` | Band (Einleitungsband, Farbabschnitte), Kontrast-Buttons | ja |
| `--elkw-band-title` | Überschrift im Band (Trägerfarbe oder Schwarz, wenn diese < 3:1) | ja |
| `--elkw-light` `#D8DBDE` | Panels, Reiter-Streifen, Filter, Auswahl, Fußleiste | nein (klassisch grau; im Stil „nahbar“ Farbwelt 20 %) |
| `--elkw-neutral-10/-40/-60` | Hover, App-Hintergründe, Trenner | nein |
| `--elkw-dark` `#474F60` | dunkle Fläche, Datumsblock unten | nein |
| `--elkw-status-*` | Fehler (14 Rot), Warnung (12 Orange), Erfolg (08 Dunkelgrün) | nein |

**Grau für Struktur, Farbe für Bedeutung.** Im Stil „klassisch“ sind Strukturflächen in jeder Farbwelt grau; so sehen Auswahl, Fehler und Hervorhebungen immer gleich aus, und verschiedene Farbwelten wirken wie eine Familie. Im Stil „nahbar“ werden sie zu zarten Abstufungen der eigenen Farbwelt (10/20 %) – nie zu einer zweiten Farbe; Statusfarben und Logo bleiben gleich. Die Akzentfarbe tritt in beiden Stilen sparsam auf.

## Anwenden

```html
<html class="elkw" data-farbwelt="08">     <!-- 01–15 oder violett; ohne Angabe: 01 -->
```

**Empfehlung nach Thema** (Designentscheidung, keine Styleguide-Vorgabe – Thema und Zielgruppe gehen vor):

| Thema, Anlass | Farbwelt |
|---|---|
| Verwaltung, Organisation, Information | 01 Dunkelblau, 02 Taubenblau, 04 Graublau |
| Ehrenamt, Aufbruch, Gemeindeentwicklung, Schöpfung | 08 Dunkelgrün, 07 Hellgrün, 06 Gelbgrün |
| Taufe, Jugend, Frische, Wasser | 10 Türkis, 09 Blaugrün, 03 Hellblau |
| Kinder, Familie, Feste, Freude | 11 Gelb, 12 Orange |
| Seelsorge, Begleitung, Senioren, Trauer | 13 Apricot, 05 Pastellviolett, 02 Taubenblau |
| Diakonie, Nächstenliebe, Passion | 15 Dunkelrot, 14 Rot |
| Landeskirche als Absender, Advent und Passion (liturgisch) | violett |

In Anwendungen mit Status Farbwelten meiden, die einer Statusfarbe gleichen (08, 12, 14, 15).

Alle Farbwelten stehen fertig in `assets/elkw-tokens.css`, Werte und Kontrastbericht in `assets/farbwelten.json`. Wer nur eine Farbe nennt („grün“), bekommt die passende Schmuckfarbe (07 Hellgrün oder 08 Dunkelgrün), keinen geschätzten Wert. Eine eigene Farbe (der Styleguide erlaubt das):

```bash
python scripts/make-farbwelt.py "#7AB51D" --name eigen --root
python scripts/make-farbwelt.py --write-presets      # nach Regeländerung alles neu erzeugen (Web)
python scripts/make-farbwelt.py --write-wpf          # dasselbe für WPF (assets/wpf/Themes/Farbwelten)
```

Farbwelten nur über die Variablen ändern, nie über Selektoren, die Bausteine überschreiben.

## Kopf und Logo

- Der Kopf ist **zweigeteilt**: oben die weiße Absenderzeile mit dem **offiziellen Logo unverändert** (Styleguide: „in der Regel auf Weiß“), darunter die Navigationsleiste in `primary`. Der violette Kreis wirkt dort als kleines Absenderzeichen und konkurriert nicht mit der Farbwelt.
- In Anwendungen: weiße App-Leiste mit Logo; die Farbe zeigt sich in Navigation, Buttons und Akzenten.
- **Graue Bild-Marke** (`assets/logo/elkw-bildmarke-grau.svg`, Styleguide: „in besonderen Fällen grau“) nur, wenn ausdrücklich ganz ohne Violett gewünscht wird – und nur auf Weiß. Auf farbigen Leisten fehlt ihr der Kontrast.
- Logo nie auf die Farbwelt umfärben.

## Druck

Dieselbe Farbwelt über `data-farbwelt` am `<html>`. `elkw-print.css` nutzt `--elkw-akzent` (Zitatfläche, Datumsblock, Balken) und `--elkw-on-akzent` (Schriftfarbe laut Styleguide-Tabelle). Grundfarben-Stufen: `--elkw-dunkelgrau-80…20`; in der Farbwelt violett zusätzlich `--elkw-dunkelviolett-80…20`. Violett selbst nie abstufen.
