# ELKW Markenkern (Styleguide, Stand März 2025)

Quelle: Corporate-Design-Styleguide der Evangelischen Landeskirche in Württemberg,
https://design.elk-wue.de (PDF: `/fileadmin/mediapool/gemeinden/E_designmanuallaki/Styleguide_ELK_WUE.pdf`).
Alle Werte unten stammen aus dem PDF. Nichts davon schätzen oder aus Bildern abgreifen.

Drei feste Parameter: **Logo**, **Sarabun**, **Farbgebung nach Farbwelten**. Das Erscheinungsbild ist verbindlich für alle, die im Namen der Landeskirche kommunizieren.

## Logo

Offizielle Dateien liegen unverändert in `assets/logo/`:

| Datei | Verwendung |
|---|---|
| `elkw-bildmarke.svg` | Bild-Marke allein (violetter Kreis, weißes Kreuz) |
| `elkw-bild-wort-marke.svg` | Bild-Wort-Marke, Text schwarz – **Regelfall** auf Weiß |
| `elkw-bild-wort-marke-text-weiss.svg` | Bild-Wort-Marke, Text weiß – auf dunklen Flächen (so im Web-Header von elk-wue.de) |
| `elkw-bildmarke-grau.svg` | Bild-Marke mit grauem Kreis (Styleguide: „in besonderen Fällen grau“) – nur auf ausdrücklichen Wunsch ohne Violett, nur auf Weiß |

Originaldownloads: https://design.elk-wue.de/downloads (auch PNG/JPG und ZIP-Pakete).

Regeln:
- Bild-Marke: württembergisches Kreuz aus vier Winkeln, weiß auf geschlossenem violettem Kreis. Kreis in Sonderfällen grau. Form und Proportion nie verändern, nie nachzeichnen.
- Bild-Wort-Marke: Wortteil 2–3 Zeilen, immer linksbündig, Zeilen abwechselnd **Sarabun Light** und **Sarabun SemiBold**. Gemeinden, Bezirke, Werke dürfen „Evangelische Landeskirche in Württemberg“ durch ihren Namen ersetzen.
- Abstand Wortteil zur Bild-Marke: ¼ des Kreisdurchmessers. Der Wortblock (Versalhöhe Zeile 1 bis Schriftlinie letzte Zeile) steht vertikal mittig zum Kreis.
- Farbe: Bild-Marke violett, Text schwarz. Ausnahme Text grau. Auf dunklem Grund Text weiß.
- **Schutzzone:** halber Kreisdurchmesser an allen vier Seiten – dort keine Texte, Bilder, Elemente.
- Auf farbigen Flächen/Bildern erlaubt bei ausreichend Kontrast. Das Kreuz bleibt **immer weiß**, nimmt nie die Hintergrundfarbe an.
- Gemeinde-Wortmarke selbst bauen: nur nach obigen Regeln (Light/SemiBold-Wechsel, linksbündig, ¼-Abstand). Bild-Marke dafür als `elkw-bildmarke.svg` einsetzen, nie neu zeichnen.

## Typografie

- Hausschrift **Sarabun** (frei, plattformübergreifend, gut lesbar auch bei Seheinschränkung).
- Schnitte: Light, Regular, SemiBold, Bold – jeweils mit Italic.
- Wenige, deutlich unterschiedliche Schnitte und Größen. Zu viele Varianten = unruhig.
- Einbindung Web/HTML: lokal über `assets/elkw-fonts.css` + `assets/fonts/` (bevorzugt, offline) oder Google Fonts
  `https://fonts.googleapis.com/css2?family=Sarabun:ital,wght@0,300;0,400;0,600;0,700;1,300;1,400;1,600;1,700&display=swap`
- Office: Word-Vorlagen der Landeskirche betten Sarabun ein.

## Farben

Hierarchie: **Hausfarbe → Grundfarben → Schmuckfarben**. Farben erzeugen Stimmung; Auswahl nach Zielgruppe und Thema.

### Hausfarbe und Grundfarben

| Rolle | HEX | RGB | CMYK | Pantone | HKS | RAL | Abstufung | Schrift darauf |
|---|---|---|---|---|---|---|---|---|
| Hausfarbe Violett | `#8D197C` | 141/25/124 | 40/100/0/0 | 254 C | 33 | 4006 Verkehrspurpur | **keine – nur Vollton** | weiß |
| Grundfarbe Dunkelviolett | `#591855` | 89/24/85 | 55/100/15/35 | 255 C | – | 4007 Purpurviolett | 10–100 % | weiß |
| Grundfarbe Dunkelgrau | `#474F60` | 71/79/96 | 75/58/40/35 | 7546 | – | 7024 Graphitgrau | 10–100 % | weiß |
| Schrift | `#000000` | | | | | | | |

„In allen Kommunikationsmitteln und Medien sollte mit dem landeskirchlichen Violett gestaltet werden“, ergänzt durch Dunkelviolett und Grau. Diese Farben sind die Konstanten für den Wiedererkennungswert.

### Schmuckfarben (15)

Abstufungsleiter jeweils 100 / 80 / 60 / 40 / 20 %; „ab“ = kleinste erlaubte Stufe.

| Nr. | Name | HEX | RGB | CMYK | Pantone | RAL | Abstufung ab | Schrift darauf |
|---|---|---|---|---|---|---|---|---|
| 01 | Dunkelblau | `#29447B` | 41/68/123 | 100/78/20/7 | 294 C | 5002 | 10 % | weiß |
| 02 | Taubenblau | `#707AA0` | 112/122/160 | 65/50/20/0 | 535 C | 5014 | 20 % | weiß |
| 03 | Hellblau | `#5EB3D2` | 94/179/210 | 75/15/0/0 | 2925 | 5012 | 20 % | weiß |
| 04 | Graublau | `#6290B1` | 98/144/177 | 70/25/15/0 | 542 C | 5024 | 20 % | schwarz oder weiß |
| 05 | Pastellviolett | `#988FA0` | 152/143/160 | 45/44/27/0 | 5285 C | 4009 | 20 % | schwarz |
| 06 | Gelbgrün | `#C9D229` | 201/210/41 | 30/0/100/0 | 390 C | – | 20 % | schwarz |
| 07 | Hellgrün | `#A3B37A` | 163/179/122 | 40/10/60/10 | 7494 C | 6021 | 20 % | schwarz oder weiß |
| 08 | Dunkelgrün | `#518471` | 81/132/113 | 80/25/60/10 | 335 C | 6000 | 10 % | weiß |
| 09 | Blaugrün | `#318294` | 49/130/148 | 85/25/35/0 | 632 C | 5021 | 10 % | weiß |
| 10 | Türkis | `#298FA5` | 41/143/165 | 77/25/28/0 | 549 C | 5018 | 10 % | weiß |
| 11 | Gelb | `#F5D403` | 245/212/3 | 0/15/100/0 | 116 C | 1023 (HKS 3) | 20 % | schwarz |
| 12 | Orange | `#DC9018` | 220/144/24 | 0/50/100/0 | 144 C | 2011 (HKS 6) | 20 % | schwarz oder weiß |
| 13 | Apricot | `#CB957D` | 203/149/125 | 13/48/50/0 | 163 C | – | 20 % | schwarz |
| 14 | Rot | `#B61231` | 182/18/49 | 10/100/80/0 | 186 C | 3020 (HKS 14) | 20 % | weiß |
| 15 | Dunkelrot | `#9C2049` | 156/32/73 | 30/100/60/0 | 207 C | 3027 | 20 % | weiß |

Hinweis „Schrift darauf“: Das ist die Vorgabe des Styleguides für Drucksachen. Für Bildschirm/Fließtext zusätzlich WCAG-Kontrast prüfen (`scripts/make-farbwelt.py`); z. B. erreicht Weiß auf Türkis nur ~3,9:1 – reicht für große Schrift, nicht für Fließtext.

### Farbwelten

- Eine Farbwelt laut Styleguide = Violett + zwei Grundfarben (Dunkelviolett, Dunkelgrau) + **genau eine** Schmuckfarbe. **Im Skill gilt die vereinfachte Regel aus farbwelt.md** (Entscheidung 10.10.2026): genau eine Farbe – eine Schmuckfarbe oder Violett – plus Neutraltöne; das Logo bleibt violett auf Weiß.
- Die Moodboards (Download „Moodboards_CD_Laki.pdf“) zeigen je Schmuckfarbe: Farbfelder mit Abstufungen, Material/Textur, Fotos.
- Schmuckfarben sind Hilfestellung, keine Pflicht. Andere Schmuckfarben/Farbwelten sind ausdrücklich erlaubt, wenn sie die gewünschte Atmosphäre treffen.
- Abstufungen (Tints) nur in den Stufen der Leiter (80/60/40/20 %, ggf. 10 %) und nur für Grund- und Schmuckfarben – **nie für die Hausfarbe Violett**.

## Briefbogen (Word-Vorlage „FINAL_Briefbogen.dotx“) – gemessene Maße

Für A4-Dokumente mit Brief-Charakter direkt übernehmen:
- A4 hoch, Ränder: oben 48 mm, links 25 mm, rechts 20 mm, unten 25 mm; Kopf-/Fußzeilenabstand 12,5 mm.
- Logo (Bild-Wort-Marke) oben rechts: ab x ≈ 147 mm, y ≈ 22 mm, Breite ≈ 58 mm.
- Fußzeile bei y ≈ 269 mm: links Bankverbindung, rechts Absender (Gemeinde, Anschrift, Telefon), klein.
- Absenderzeile über dem Adressfeld: „Ev. Kirchengemeinde · Musterstraße 20 · 70123 Musterhausen“.
