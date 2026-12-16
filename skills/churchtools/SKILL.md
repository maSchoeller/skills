---
name: churchtools
description: Zugriff auf die ChurchTools-REST-API der Ev. Verbundkirchengemeinde Dornstetten (elkw1608.krz.tools, ELKW/KRZ) – Personen, Gruppen, Mitglieder, Events/Dienstplaene, Kalender/Termine, Agenden, Lieder, Ressourcen/Raumbuchungen, Abwesenheiten, Wiki, Posts, Tags, Finanzen und alle uebrigen Ressourcen. Verwenden, sobald der Nutzer ChurchTools, CT, krz.tools, elkw1608, Gemeindeverwaltung-Daten, Dienstplan, Gottesdienstplanung, Gemeindeglieder, Geburtstage, Gruppenmitglieder, Termine/Kalender der Gemeinde oder Raumbuchungen erwaehnt – auch wenn "API" nicht faellt.
---

# ChurchTools-API (elkw1608.krz.tools)

Instanz: `https://elkw1608.krz.tools` (ChurchTools 3.137.x), API-Basis `/api`.
Auth: Header `Authorization: Login <token>` – erledigt der Client automatisch.

## Client

Alles laeuft ueber das PowerShell-Skript (PowerShell 7 oder 5.1):

```powershell
$ct = "$env:USERPROFILE\.claude\skills\churchtools\scripts\ct.ps1"
& $ct token-status                                   # Token vorhanden?
& $ct whoami                                         # Wer bin ich / Verbindung ok?
& $ct get /persons -Query 'query=Mueller&limit=20'
& $ct get /groups -All                               # alle Seiten zusammenfuehren
& $ct get /calendars/appointments -Query 'calendar_ids[]=2&calendar_ids[]=5&from=2026-10-01&to=2026-10-31'
& $ct post /pfad -Body '{"feld":"wert"}'             # auch put / patch / delete
& $ct post /pfad -BodyFile body.json                 # grosse/umlautreiche Bodies
& $ct post /labels -Body '{...}' -OutFile etiketten.pdf  # Binaerantworten (PDF etc.) speichern
& $ct get /persons -DryRun                           # URL nur anzeigen
& $ct search geburtstag                              # Endpoint-Index durchsuchen (englische Begriffe treffen besser: birthday)
& $ct describe '/groups/{id}/members' GET            # Parameter + Body/Antwort-Schema
& $ct update-spec                                    # OpenAPI-Spec + Index nach CT-Update erneuern
```

Ausgabe ist JSON (UTF-8) auf stdout; Fehler kommen als `HTTP <code> ...` + Fehler-JSON auf stderr mit Exit-Code 1.
Fuer Auswertungen das JSON in PowerShell mit `ConvertFrom-Json` weiterverarbeiten, statt grosse Rohdaten in den Chat zu kippen.

### Token fehlt?

Wenn `token-status` "Kein Token" meldet: den Nutzer bitten, **selbst** in einem Terminal auszufuehren (die Eingabe ist verdeckt, der Token landet nie im Chat):

```
powershell -ExecutionPolicy Bypass -File "%USERPROFILE%\.claude\skills\churchtools\scripts\ct.ps1" set-token
```

Gespeichert wird DPAPI-verschluesselt in `%APPDATA%\ChurchTools\token.dat` (nur dieser Windows-Benutzer kann entschluesseln). `CHURCHTOOLS_TOKEN` (Umgebungsvariable) hat Vorrang. Den Token nie ausgeben, loggen oder in Dateien schreiben. Bei HTTP 401 ist der Token ungueltig/abgelaufen -> neu setzen lassen.

## Endpoint finden – Vorgehen

1. `& $ct search <begriff>` oder in [reference/endpoints.md](reference/endpoints.md) nachschlagen (809 Operationen, nach Bereich gruppiert; `*` = Pflichtparameter, `[body]` = JSON-Body).
2. Vor jedem POST/PUT/PATCH oder bei unklaren Parametern: `& $ct describe <pfad> <METHOD>` (liest die volle Spec `reference/openapi.json`, 30 MB – nie komplett einlesen).
3. Aufruf machen, Ergebnis zusammenfassen.

## API-Konventionen

- Antworten: `{ "data": ..., "meta": { "pagination": { total, limit, current, lastPage } } }`. Listen sind paginiert (`page`, `limit`); `-All` sammelt alle Seiten ein.
- Array-Parameter mit `[]`: `ids[]=1&ids[]=2`, `calendar_ids[]=3`. Datumswerte `YYYY-MM-DD`, Zeitpunkte ISO-8601 UTC.
- `include` / `include[]` laedt Unterobjekte mit (z.B. `include=eventServices` bei `/events`, `include[]=tags`).
- Pfadparameter heissen in der Spec unterschiedlich (`{personId}`, `{groupId}`, …); `describe` akzeptiert auch `{id}`.
- Die Berechtigungen des Token-Benutzers gelten: 403 = fehlendes Recht, nicht unbedingt ein falscher Aufruf.
- Viele DELETE-Endpunkte haben `?dry_run=true` bzw. `dryRun` – zum Pruefen der Auswirkungen nutzen.

## Wichtige Einstiege

| Thema | Endpunkte |
|---|---|
| Ich / Suche | `GET /whoami`, `GET /search?query=...&domain_types[]=person` |
| Personen | `GET /persons` (query, firstName, lastName, email, status_ids[]), `GET /persons/{personId}`, `GET /persons/{personId}/groups`, `GET /persons/birthdays?start_date&end_date` |
| Gruppen | `GET /groups` (viele Filter), `GET /groups/{groupId}`, `GET /groups/{groupId}/members`, `GET /group/grouptypes`, `GET /group/roles` |
| Events / Dienste | `GET /events?from&to&include=eventServices`, `GET /events/{eventId}`, `GET /events/{eventId}/agenda`, `GET /services`, `GET /servicegroups` |
| Kalender | `GET /calendars`, `GET /calendars/appointments?calendar_ids[]=..&from&to`, `GET /calendars/{calendarId}/appointments` |
| Ressourcen | `GET /resources`, `GET /resourcetypes`, `GET /bookings` (Raum-/Ressourcenbuchungen), `GET /resource/masterdata` |
| Lieder | `GET /songs?query=...`, Arrangements unter `/songs/{songId}/...` |
| Stammdaten | Bereich "MasterData" / `GET /person/masterdata`, `/event/masterdata` u.a. – IDs fuer Status, Campus, Gruppentypen aufloesen |

Weitere Bereiche: Absence, Wiki, Post, Chat, File, Tag, Note, Follow-Up, Finance (129 Ops), Permission, Checkin, Bulkletter, DynamicGroups. Bereich "Hidden" = interne Endpunkte, nur wenn nichts anderes passt.

## Regeln (echte Gemeindedaten!)

- **Lesen** (GET) darf ohne Rueckfrage erfolgen.
- **Schreiben/Loeschen** (POST, PUT, PATCH, DELETE): vorher dem Nutzer genau zeigen, was geaendert wird (Methode, Pfad, Body, betroffene Datensaetze) und auf ausdrueckliches OK warten. Erst `-DryRun` bzw. `dry_run=true`, dann echt. Massenaenderungen nur nach separater Bestaetigung.
- Personenbezogene Daten (DSGVO/DSG-EKD) sparsam ausgeben: nur die Felder zeigen, die fuer die Frage noetig sind; keine Personendaten in Dateien ausserhalb des Arbeitsordners oder an externe Dienste senden.
- Bei Ergebnissen die Antwort auswerten und zusammenfassen statt Rohdaten zu wiederholen.
