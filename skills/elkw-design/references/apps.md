# Webanwendungen

Eine Website will gelesen werden, eine Anwendung will bedient werden. Die App-Ebene (`assets/elkw-app.css`, Galerie `assets/app-components.html`) ergänzt die Basis-Bausteine um das, was zum Arbeiten nötig ist. Leitlinie: **Die Bausteine bleiben ELKW** (Sarabun, 1-px-Rahmen, keine Schatten, Rechtecke statt Pills, eine Farbwelt); **neu ist nur, was zum Arbeiten nötig ist, und alles davon ist aus vorhandenen Werten abgeleitet**.

Einbinden:
```html
<html class="elkw" data-dichte="arbeiten" data-farbwelt="01">            <!-- Stil nahbar: zusätzlich data-stil="nahbar" -->
<link rel="stylesheet" href="elkw-fonts.css"><link rel="stylesheet" href="elkw-tokens.css">
<link rel="stylesheet" href="elkw-components.css"><link rel="stylesheet" href="elkw-app.css">
<link rel="stylesheet" href="elkw-nahbar.css">                           <!-- nur im Stil nahbar, immer zuletzt -->
```

## Dichte

| | Lesen (Website) | Arbeiten (`data-dichte="arbeiten"`) |
|---|---|---|
| Grundschrift | 18 px | 16 px |
| Felder | 41 px | 36 px |
| Abstände | großzügig, 4rem-Bänder | 1–1,5rem |
| Überschriften | 200/150/135 % | 24/20/18 px |

## App-Rahmen

```
┌ App-Leiste (weiß): [☰] Logo │ Anwendungsname ............ Suche · Benutzer ┐
├ Seitennavigation (grau) ┬ Brotkrumen                                        │
│  Gruppe                 │ Seitentitel ........................ Hauptaktion  │
│ ▌aktiver Punkt          │ [Werkzeugleiste: Suche · Filter ....... Aktionen] │
│  Punkt            12    │ Arbeitsfläche (Tabelle / Cards / Formular)        │
└─────────────────────────┴───────────────────────────────────────────────────┘
```

- `.elkw-app` > `.elkw-app__bar.elkw-appbar` + `.elkw-app__nav.elkw-sidenav` + `.elkw-app__main`. Nur der Arbeitsbereich scrollt; unter 1024 px wird die Navigation über `.elkw-appbar__toggle` aufgeklappt.
- **Wenige Bereiche (≤ 6):** `.elkw-app.elkw-app--topnav` mit `div.elkw-app__topnav.elkw-header > .elkw-header__inner > nav.elkw-nav` zwischen App-Leiste und Arbeitsbereich (Beispiel in der Galerie unter „App-Rahmen“). Unter 1024 px öffnet der Toggle der App-Leiste die Navigation (`.elkw-nav.is-open`).
- **Detailspalte:** `.elkw-app__main--split` (Inhalt + 20rem) oder ein Drawer.
- Seitennavigation: aktiver Punkt weiß und fett, mit 4-px-Balken in der Akzentfarbe (der senkrechte Balken der Moodboards; im Stil „nahbar“ stattdessen weich hinterlegt); Gruppenüberschriften als `.elkw-kicker`; Anzahlen mit `.elkw-count`.

## Bausteine (elkw-app.css)

| Bedarf | Baustein | Hinweise |
|---|---|---|
| Orientierung | `.elkw-breadcrumb`, `.elkw-pagehead` | Titel links, max. eine Hauptaktion rechts |
| Suchen, Filtern | `.elkw-toolbar` | graue Fläche, Felder mit Label, Aktionen rechts ohne Pfeil |
| Massenaktionen | `.elkw-toolbar--selection` | erscheint bei Auswahl, Fläche akzent-10 |
| Daten | `.elkw-table.elkw-datatable.elkw-table--select` | Kopf fest, `.elkw-sort` + `aria-sort`, `.select`-Spalte, `.num` rechtsbündig, `.rowactions` |
| Zeilenaktionen | `.elkw-btn--text` oder `.elkw-menu` (details) | Menü mit 1-px-Rahmen, ohne Schatten |
| Seiten | `.elkw-tablefoot` + `.elkw-pagination` | aktuelle Seite in action |
| Status | `.elkw-status--erfolg/-warnung/-fehler/-aktiv/-offen` | Wort + Quadrat, nie Farbe allein |
| Meldungen | `.elkw-alert` (+ `--hinweis/-erfolg/-warnung/-fehler`) | weiße Box, 1 px, Balken links; Titel mit Doppelpunkt („Fehler:“) |
| Fehlerübersicht | `.elkw-alert--fehler` mit Sprunglinks | oben im Formular, `role="alert"` |
| Formulare | `.elkw-fieldset`, `.elkw-required`, `.elkw-field-error`, `.elkw-choice`, `.elkw-formactions` | Labels über Feldern, Pflichtfeld „*“ mit Legende |
| Schritte | `.elkw-steps` (`.done`, `aria-current="step"`) | Rechtecke mit Nummer |
| Kennzahlen | `.elkw-stats` (dl) | Zahlenzeile auf Grau (nahbar: weiße Felder, Zahl Light), keine Icon-Kacheln |
| Details | `.elkw-details` (dl) | zweispaltig, mobil einspaltig |
| Bearbeiten im Kontext | `.elkw-drawer` (dialog) | rechts, volle Höhe, Kopf grau, Aktionen unten |
| Rückfrage | `.elkw-dialog--center` | Abbrechen (Outline) + Aktion |
| Leer | `.elkw-empty` | Satz + Aktion |
| Laden | `.elkw-loading` + `aria-busy` | Text, keine Spinner |

## Layout-Muster (in app-components.html)

1. **Liste → Detail:** Seitenkopf, Werkzeugleiste, Datentabelle, Detail als Infobox in der Split-Spalte oder Drawer.
2. **Formular in Schritten:** Schritte, Fehlerübersicht, Fieldsets, Aktionen unten rechts (Zurück Outline, Weiter Standard mit Pfeil).
3. **Übersicht:** Kennzahlen, „Als Nächstes“ (Terminliste), Aufgaben-Panel.
4. **Einstellungen:** Reiter, Fieldsets, Erfolgsmeldung, Speichern.
5. **Leerer Start:** Leer-Zustand mit Haupt- und Nebenaktion.

## Stil

Anwendungen gibt es in beiden Stilen (look-and-feel.md): **klassisch** für Verwaltung und formale Abläufe, **nahbar** (`data-stil="nahbar"`, `elkw-nahbar.css` zuletzt laden) für Anwendungen, die Menschen begleiten. Im Stil „nahbar“ sind Übersichtsseiten mit `.elkw-hello`, `.elkw-surface`, `.elkw-people`, `.elkw-word` und `.elkw-segments` aufgebaut; Arbeitslisten bleiben Datentabellen.

## Regeln

- **Buttons:** Pfeil, wenn der Klick zu einer anderen Ansicht oder Seite führt („Weiter“, „Öffnen“, „Alle Buchungen“). Ohne Pfeil (`--noarrow`), wenn auf derselben Ansicht etwas geschieht oder sich ein Dialog oder Drawer öffnet („Neue Buchung“ als Drawer, „Speichern“, „Senden“, „Filtern“, „Löschen“). In Formularen in Schritten: „Weiter“ mit Pfeil, „Zurück“ Outline ohne Pfeil, der letzte Schritt („Senden“) ohne Pfeil. Pro Bereich eine Hauptaktion; Nebenaktionen Outline, Tertiäres als Textbutton.
- **Farbe:** Statusfarben nur als Quadrat oder Balken; Bedeutung immer als Wort. Strukturflächen grau (klassisch) bzw. Farbwelt-Grundton (nahbar). Die Akzentfarbe markiert Aktives.
- **Meldungen:** Rückmeldung nach Aktionen als `.elkw-alert` oben im Inhalt (keine Toasts). Varianten: `--hinweis` (neutral, Farbwelt), `--erfolg`, `--warnung` (etwas braucht Aufmerksamkeit, Arbeit geht weiter), `--fehler` (Aktion ist gescheitert oder Angaben fehlen). Titel immer mit Doppelpunkt: „Hinweis:“, „Gespeichert:“, „Achtung:“, „Fehler:“.
- **Zwei Rottöne:** `--elkw-status-fehler` (#B61231, Schmuckfarbe Rot) für Status und Meldungen; `--elkw-error` (#FF0000, gemessen elk-wue.de) nur für den Rahmen fehlerhafter Felder.
- **Statuszuordnung:** neu/angefragt/Entwurf = `--offen`, in Bearbeitung/aktiv/gesucht/verfügbar = `--aktiv`, bestätigt/erledigt = `--erfolg`, Frist/Rückfrage nötig = `--warnung`, abgelehnt/storniert/gescheitert = `--fehler`.
- **Fokusführung:** Nach einem **Bereichs- oder Seitenwechsel** ohne Neuladen den Fokus auf die H1 setzen (`tabindex="-1"`, kein sichtbarer Rahmen). Beim Wechsel über **Reiter** bleibt der Fokus auf dem Reiter (Tabs-Muster). `showModal()` macht die Seite dahinter inert; dass Tab aus dem Dialog zur Browser-Oberfläche springt, ist zulässig – kein eigener Fokus-Einschluss nötig. Dialoge mit `showModal()`; beim Schließen Fokus zurück zum Auslöser – wurde er neu gezeichnet, zum gleichwertigen neuen Element. Ein Dialog darf über einem Drawer liegen (beide `showModal()`); nach dem Dialog geht der Fokus in den Drawer zurück.
- **Ansicht wechseln (Karten/Tabelle, Liste/Kalender):** Reiter `.elkw-tabs` mit je einem Tabpanel. **Filtern** (Teilmenge derselben Ansicht): Segmente `.elkw-segments`. Tastatur für Reiter, Segmente, Toggles und Dialoge liefert `assets/elkw-behaviors.js`.
- **Sprunglink:** Ziel `main id="inhalt"`; `elkw-behaviors.js` setzt den Fokus, ohne die Adresse zu ändern (verträgt Hash-Routing).
- **Einwilligung:** Checkbox in `.elkw-choice` mit `.elkw-required` am Text; Fehlertext darunter. Unter einem Feld zuerst der Hinweis (`.elkw-hint`), darunter der Fehlertext (`.elkw-field-error`). Links in der Fehlerübersicht setzen den Fokus per Skript ins Feld und ändern die Adresse nicht.
- **Monatskürzel:** „Jan.“, „Feb.“, „März“, „Apr.“, „Mai“, „Juni“, „Juli“, „Aug.“, „Sept.“, „Okt.“, „Nov.“, „Dez.“ – nicht dem Browser-Kürzel überlassen.
- **Datum und Uhrzeit:** native Felder (`type="date"`, `type="time"`); die Anzeige folgt der Spracheinstellung des Browsers. Ist ein deutsches Format zwingend, ein Textfeld mit Hinweis „TT.MM.JJJJ“ und Prüfung verwenden.
- **Fokus zwischen Schritten:** auf die Legende bzw. Überschrift des neuen Schritts (`tabindex="-1"`). Verschwindet der Auslöser einer Aktion, geht der Fokus auf die Ergebnis-Meldung.
- **Schrift offline:** `assets/elkw-fonts.css` + `assets/fonts/` statt Google Fonts einbinden.
- **Tastatur und Screenreader:** sichtbarer Fokus (2 px schwarz, 4 px Abstand), `aria-current` in Navigation und Schritten, `aria-sort`, `aria-selected`, `aria-invalid` + `aria-describedby`, `role="alert"` für Fehler, Dialoge mit `showModal()` und Fokusrückgabe.
- **Breiten:** Desktop-Verwaltung bei 1280–1440 px ohne Scrollen nutzbar; unter 1024 px einspaltig, Tabellen horizontal scrollbar oder `--stack`.
- **Nicht:** Schatten, Toasts, Badges/Pills, Spinner, Icon-Kacheln, Ampelflächen, Farbverläufe, zweite Zusatzfarbe.

## Frameworks

Die Klassen sind frameworkneutral (React, Vue, Blazor, serverseitiges HTML). Werte für andere Werkzeuge: `assets/farbwelten.json`. WPF/Blazor Hybrid: wpf.md mit fertiger Bibliothek in `assets/wpf/`.
