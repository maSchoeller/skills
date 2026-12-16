# WPF (native Controls) und Blazor Hybrid

Für WPF gibt es eine **fertige, getestete Bibliothek** in `assets/wpf/`. Sie stammt aus einer vollständigen Beispiel-App (Raumbuchung, .NET 10, nur native Controls, keine Fremdbibliotheken): Build ohne Warnungen, 43 Logik-Selbsttests, in beiden Stilen gerendert. **Nicht neu schreiben – kopieren und verwenden.** Gleiche Rollen, Farbwelten und Regeln wie im Web (components.md, apps.md, farbwelt.md).

## Dateien

```
assets/wpf/
  Themes/
    Farbwelten/Elkw.Farbwelt.01.xaml … 15.xaml, Elkw.Farbwelt.violett.xaml   (generiert: make-farbwelt.py --write-wpf)
    Elkw.Base.xaml          Schrift, Dichte „Arbeiten“, Pinsel, Fokus, Text- und Flächenstile, Buttons, Navigation
    Elkw.Controls.xaml      Vorlagen für alle Standard-Controls (ohne Verläufe und Schatten)
    Elkw.Stil.Klassisch.xaml   eckig, Strukturflächen grau
    Elkw.Stil.Nahbar.xaml      Grundton, weiße Flächen, 12/6/8, Light-Überschriften
    Elkw.Logo.xaml          offizielle Bild-Wort-Marke als DrawingImage (Pfade 1:1 aus dem SVG)
  Starter/                  App.xaml (+ Kultur de-DE), MainWindow (App-Rahmen), Views/ConfirmDialog, ElkwApp.csproj
```

Neues Projekt: `Starter/` kopieren, `Themes/` daneben, `assets/fonts/*` nach `Fonts/` (Build Action Resource, steht im csproj). Namespace `ElkwApp` anpassen. Die Starter-Vorlage baut ohne Fehler und Warnungen.

## Merge-Reihenfolge (wichtig)

```xml
<ResourceDictionary.MergedDictionaries>
  <ResourceDictionary Source="Themes/Farbwelten/Elkw.Farbwelt.01.xaml"/>  <!-- [0] Farbwelt, zur Laufzeit austauschbar -->
  <ResourceDictionary Source="Themes/Elkw.Base.xaml"/>
  <ResourceDictionary Source="Themes/Elkw.Controls.xaml"/>
  <ResourceDictionary Source="Themes/Elkw.Stil.Klassisch.xaml"/>          <!-- ODER Elkw.Stil.Nahbar.xaml -->
  <ResourceDictionary Source="Themes/Elkw.Logo.xaml"/>
</ResourceDictionary.MergedDictionaries>
```

- **Farbwelt wechseln:** `MergedDictionaries[0]` ersetzen. Alle farbabhängigen Werte werden über `DynamicResource` bezogen.
- **Stil wechseln:** das Stil-Dictionary ersetzen. Es überschreibt Radien sowie die Stil-Pinsel `ElkwGroundBrush`, `ElkwPanelBrush`, `ElkwCardBorderBrush`, `ElkwLightBrush`, `ElkwNeutral10Brush`, `ElkwBorderBrush`, `ElkwTableBorderBrush`, `ElkwTableHeadBrush`, `ElkwStatBrush` und die Schriftgewichte `ElkwH1Weight`, `ElkwStatWeight`.
- „Gemeinde“ (klassisch mit Rundungen) = Klassisch-Datei mit Radien 12/6/8.
- Eigene Farbe: `python scripts/make-farbwelt.py "#HEX" --name eigen` liefert die Werte. Die WPF-Datei nach dem Muster der generierten anlegen.

## Stile und Schlüssel (Auswahl)

| Zweck | Schlüssel |
|---|---|
| Text | `ElkwText`, `ElkwSmall`, `ElkwH1`–`ElkwH4`, `ElkwKicker` (Versalien per Converter – WPF setzt Text nicht selbst in Großbuchstaben), `ElkwLabel`, `ElkwHint`, `ElkwFieldError` |
| Buttons | `ElkwButton`, `ElkwButtonOutline`, `ElkwButtonContrast`, `ElkwButtonLight`, `ElkwButtonText`, `ElkwLinkButton`; `Tag="NoArrow"` = ohne Pfeil |
| Rahmen | `ElkwAppBar` (weiß), `ElkwHeaderBar` (primary) + `ElkwNavItem` (RadioButton, aktiver Punkt unterstrichen) |
| Flächen | `ElkwInfobox`(+`Title`), `ElkwLightPanel` + `ElkwPanelTitle`, `ElkwCard`, `ElkwToolbar`, `ElkwToolbarSelection`, `ElkwEmpty`, `ElkwAlert` + `ElkwAlertTitle`, `ElkwStatCell` + `ElkwStatNumber`, `ElkwDetailTerm/-Value`, `ElkwDivider`, `ElkwDialogSurface` |
| Fokus | `ElkwFocus` (2 px schwarz, 4 px außen), `ElkwFocusOnColor` (gelb, auf farbigen Leisten), `ElkwFocusInset` (innen, für Zellen, Reiter, Listen – sonst schneidet der ScrollViewer ihn ab) |
| Controls (implizit) | TextBox, ComboBox (+Item), CheckBox, RadioButton, ScrollBar, DatePicker (+TextBox, Calendar, CalendarItem/-DayButton/-Button), DataGrid (`ElkwDataGrid`, Header, Cell, Row), TabControl/TabItem, Expander (Aufklapp), ContextMenu, MenuItem, Separator, ToolTip, ListBox(+Item) |

## Regeln und Stolperstellen (aus dem Test)

1. **App-Rahmen wie apps.md:**
   - Weiße App-Leiste mit dem offiziellen Logo (`{StaticResource ElkwLogo}`), Trennstrich, Anwendungsname, Benutzer rechts.
   - Darunter `ElkwHeaderBar` mit `ElkwNavItem`-RadioButtons (≤ 6 Bereiche). Für mehr Bereiche eine linke `ListBox` im Stil der Seitennavigation.
   - Das Logo **nie** auf die farbige Leiste setzen.
2. **Arbeitsbereich** in ein `Border` mit `Background="{DynamicResource ElkwGroundBrush}"` legen. `ContentControl` und `ContentPresenter` zeichnen ihren `Background` nicht, ohne das Border fehlt im Stil „nahbar“ der Grundton.
3. **Logo:** WPF kann kein SVG. `Elkw.Logo.xaml` enthält die Pfade 1:1 (Füllregel nonzero über „F1“). Keine Fremdbibliothek, nicht nachzeichnen.
4. **Keine Schatten, keine Verläufe:**
   - Die Vorlagen ersetzen die Standard-Chrome. Popups (ComboBox, DatePicker, ContextMenu, ToolTip) haben `HasDropShadow=False` bzw. `AllowsTransparency=False` ohne DropShadowChrome.
   - SystemColors zu überschreiben reicht dafür **nicht**.
5. **DatePicker/Calendar:** Die Teilstile wirken nur über `CalendarStyle`, `CalendarItemStyle`, `CalendarDayButtonStyle` und `CalendarButtonStyle`, nicht implizit. Sonst erscheint der Standardkalender mit Verlauf. Kein Wasserzeichen; Hinweis „Format TT.MM.JJJJ“ unter dem Feld. Der Fokusring hängt an `IsKeyboardFocusWithin`, weil das innere Textfeld den Fokus trägt.
6. **Kultur:** `de-DE` im statischen Konstruktor von `App` setzen (siehe Starter), inklusive `FrameworkElement.LanguageProperty`. In einer async-Startmethode wirkt sie nicht auf Bindungen.
7. **Fehler:**
   - Validierung über `INotifyDataErrorInfo`; `Validation.ErrorTemplate` leer (`ElkwNoErrorTemplate`).
   - Feld rot (`#FF0000` Rahmen, 10 % Fläche) über einen Trigger auf `Validation.HasError`, Text „Fehler: …“ darunter (`ElkwFieldError`).
   - Fehlerübersicht als `ElkwAlert` in `--elkw-status-fehler` (#B61231) mit Links, die den Fokus ins Feld setzen.
8. **Dialog:**
   - Eigenes Fenster mit `WindowStyle=None`, `AllowsTransparency=True`, `Background=Transparent`. Sonst entstehen unter Windows 11 DWM-Schatten und runde Ecken.
   - Inhalt in `ElkwDialogSurface`, mit 1-px-Kante.
   - Der Hintergrund ist eine `ElkwOverlayBrush`-Fläche über dem Hauptfenster (Starter: `MainWindow.Confirm`).
   - Esc = Abbrechen (`IsCancel`), Enter = Bestätigen (`IsDefault`, Fokus); danach Fokus zurück zum Auslöser.
9. **Fokus:** Den Fokusrahmen zeigt WPF nur nach Tastatureingabe, das entspricht `:focus-visible`. Er erscheint deshalb nicht in per RenderTargetBitmap gerenderten Screenshots, sondern muss von Hand geprüft werden. H1 und Schrittüberschriften sind fokussierbar, aber ohne Rahmen (Ziel der Fokusführung).
10. **DataGrid:**
    - Spaltenköpfe sind fokussierbar; Leertaste oder Enter sortiert, Sortierpfeile ↕ ↑ ↓.
    - Auswahl-Checkbox und Zeilenauswahl sind getrennt: Die Checkbox steuert die Mehrfachauswahl, die Zeilenauswahl öffnet das Detail.
    - Keine Windows-Blauauswahl.
    - `VerticalAlignment=Top`, sonst läuft die Gitterlinie bis zum unteren Rand.
11. **Status:** Wort mit 10-px-Quadrat in Statusfarbe, normale Schrift. Meldungen: weißes Feld, 1 px, Balken links, Titel mit Doppelpunkt.

## Testen

Bewährt hat sich ein Schalter `--screenshots <ordner>`: Er öffnet jede Ansicht, die Dialoge, geöffnete Popups und die Fehlerzustände und rendert sie per RenderTargetBitmap (1280 × 800, 1440 × 900); danach beendet sich die App. Dazu `--selftest` für die Logik ohne Oberfläche. Die PNGs gegen look-and-feel.md prüfen: Farben aus der Farbwelt, keine Schatten, keine Verläufe, 1-px-Rahmen, Sarabun, Logo unverändert auf Weiß. Den Fokus von Hand prüfen.

## Blazor Hybrid (BlazorWebView)

- **Host (XAML):** Fenster, Titel, Mindestgröße, Icon, native Dialoge und Dateiauswahl. Hintergrund Weiß. Keine eigene Header-Leiste, wenn Razor eine hat.
- **Razor/CSS:** gesamte Oberfläche mit `elkw-tokens.css`, `elkw-components.css`, `elkw-app.css` (+ `elkw-nahbar.css`). Sarabun lokal mit `elkw-fonts.css` unter `wwwroot`.
- **Eine Farbwelt für beide:** dasselbe `Elkw.Farbwelt.NN.xaml` im Host und `data-farbwelt="NN"` in `index.html`. Ein Wechsel im Host wird per JS-Interop als `document.documentElement.dataset.farbwelt` gesetzt.
