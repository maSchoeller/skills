<#
.SYNOPSIS
  ChurchTools-API-Client fuer elkw1608.krz.tools (oder eine andere Instanz).

.DESCRIPTION
  Der Login-Token wird mit Windows-DPAPI verschluesselt unter
  %APPDATA%\ChurchTools\token.dat abgelegt (nur dein Windows-Benutzer auf
  diesem PC kann ihn entschluesseln). Die Umgebungsvariable CHURCHTOOLS_TOKEN
  hat Vorrang vor der gespeicherten Datei.

.EXAMPLE
  ct.ps1 set-token                      # Token einmalig eingeben und speichern
  ct.ps1 whoami                         # Verbindung pruefen
  ct.ps1 get /persons -Query 'query=Mueller&limit=20'
  ct.ps1 get /groups -All               # alle Seiten einsammeln
  ct.ps1 get /events -Query 'from=2026-10-01&to=2026-12-31'
  ct.ps1 post /persons/123/tags -Body '{"name":"Test"}'
  ct.ps1 describe /persons/{id} GET     # Parameter/Schema aus der OpenAPI-Spec
  ct.ps1 search birthday                # Endpoint-Index durchsuchen
#>
[CmdletBinding()]
param(
    [Parameter(Position = 0, Mandatory = $true)]
    [ValidateSet('set-token', 'clear-token', 'token-status', 'whoami', 'info',
        'get', 'post', 'put', 'patch', 'delete', 'describe', 'search', 'update-spec')]
    [string]$Command,

    [Parameter(Position = 1)]
    [string]$Path,

    [Parameter(Position = 2)]
    [string]$Method,

    # Query-String, z.B. 'limit=50&ids[]=1&ids[]=2'
    [string]$Query,

    # JSON-Body als String
    [string]$Body,

    # JSON-Body aus Datei (UTF-8)
    [string]$BodyFile,

    # Bei GET alle Seiten (meta.pagination) einsammeln
    [switch]$All,

    # Seitengroesse fuer -All
    [int]$PageSize = 200,

    # Antwort (z.B. PDF/Datei) binaer in Datei schreiben
    [string]$OutFile,

    # Anfrage nur anzeigen, nicht senden
    [switch]$DryRun,

    # Basis-URL der Instanz
    [string]$BaseUrl = $(if ($env:CHURCHTOOLS_URL) { $env:CHURCHTOOLS_URL } else { 'https://elkw1608.krz.tools' }),

    # Tiefe fuer describe
    [int]$Depth = 3
)

$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8

$SkillRoot = Split-Path -Parent $PSScriptRoot
$TokenDir = Join-Path $env:APPDATA 'ChurchTools'
$TokenFile = Join-Path $TokenDir 'token.dat'
$BaseUrl = $BaseUrl.TrimEnd('/')
$ApiUrl = "$BaseUrl/api"

Add-Type -AssemblyName System.Net.Http
Add-Type -AssemblyName System.Security

function Save-Token([string]$Plain) {
    if (-not (Test-Path $TokenDir)) { New-Item -ItemType Directory -Path $TokenDir | Out-Null }
    $bytes = [System.Text.Encoding]::UTF8.GetBytes($Plain)
    $enc = [System.Security.Cryptography.ProtectedData]::Protect(
        $bytes, $null, [System.Security.Cryptography.DataProtectionScope]::CurrentUser)
    [System.IO.File]::WriteAllText($TokenFile, [Convert]::ToBase64String($enc))
}

function Get-Token {
    if ($env:CHURCHTOOLS_TOKEN) { return $env:CHURCHTOOLS_TOKEN }
    if (-not (Test-Path $TokenFile)) {
        throw "Kein Token gespeichert. Bitte im Terminal ausfuehren: powershell -File `"$PSCommandPath`" set-token"
    }
    $enc = [Convert]::FromBase64String([System.IO.File]::ReadAllText($TokenFile).Trim())
    $bytes = [System.Security.Cryptography.ProtectedData]::Unprotect(
        $enc, $null, [System.Security.Cryptography.DataProtectionScope]::CurrentUser)
    return [System.Text.Encoding]::UTF8.GetString($bytes)
}

$script:Client = $null
function Get-Client {
    if (-not $script:Client) {
        $script:Client = New-Object System.Net.Http.HttpClient
        $script:Client.Timeout = [TimeSpan]::FromSeconds(120)
        $script:Client.DefaultRequestHeaders.Add('Accept', 'application/json')
    }
    return $script:Client
}

function Build-Url([string]$P, [string]$Q) {
    if ($P -match '^https?://') { $url = $P }
    else {
        $P = '/' + $P.TrimStart('/')
        if ($P -like '/api/*') { $P = $P.Substring(4) }
        $url = "$ApiUrl$P"
    }
    if ($Q) { $url += $(if ($url.Contains('?')) { '&' } else { '?' }) + $Q.TrimStart('?') }
    return $url
}

function Invoke-Ct([string]$Verb, [string]$Url, [string]$Json, [string]$SaveTo) {
    if ($DryRun) {
        Write-Output "[DryRun] $($Verb.ToUpper()) $Url"
        if ($Json) { Write-Output $Json }
        return $null
    }
    $req = New-Object System.Net.Http.HttpRequestMessage ([System.Net.Http.HttpMethod]::new($Verb.ToUpper())), $Url
    $req.Headers.TryAddWithoutValidation('Authorization', "Login $(Get-Token)") | Out-Null
    if ($Json) {
        $req.Content = New-Object System.Net.Http.StringContent $Json, ([System.Text.Encoding]::UTF8), 'application/json'
    }
    $resp = (Get-Client).SendAsync($req).GetAwaiter().GetResult()
    $code = [int]$resp.StatusCode
    if ($SaveTo -and $resp.IsSuccessStatusCode) {
        $bytes = $resp.Content.ReadAsByteArrayAsync().GetAwaiter().GetResult()
        [System.IO.File]::WriteAllBytes($SaveTo, $bytes)
        Write-Output "Gespeichert: $SaveTo ($($bytes.Length) Bytes, HTTP $code)"
        return $null
    }
    $bytes = $resp.Content.ReadAsByteArrayAsync().GetAwaiter().GetResult()
    $text = [System.Text.Encoding]::UTF8.GetString($bytes)
    if (-not $resp.IsSuccessStatusCode) {
        [Console]::Error.WriteLine("HTTP $code $($resp.ReasonPhrase) bei $($Verb.ToUpper()) $Url")
        [Console]::Error.WriteLine($text)
        exit 1
    }
    if ($code -eq 204 -or -not $text) { return "HTTP $code (kein Inhalt)" }
    return $text
}

function Get-JsonBody {
    if ($BodyFile) { return [System.IO.File]::ReadAllText((Resolve-Path $BodyFile), [System.Text.Encoding]::UTF8) }
    return $Body
}

function Get-AllPages([string]$P, [string]$Q) {
    $items = New-Object System.Collections.ArrayList
    $page = 1
    $baseQ = (($Q -split '&') | Where-Object { $_ -and $_ -notmatch '^(page|limit)=' }) -join '&'
    while ($true) {
        $pq = "page=$page&limit=$PageSize"
        if ($baseQ) { $pq = "$baseQ&$pq" }
        $obj = (Invoke-Ct 'get' (Build-Url $P $pq) $null $null) | ConvertFrom-Json
        foreach ($d in @($obj.data)) { [void]$items.Add($d) }
        $pg = $obj.meta.pagination
        if (-not $pg -or $page -ge [int]$pg.lastPage) { break }
        $page++
    }
    $result = [ordered]@{ data = $items; meta = @{ count = $items.Count; pages = $page } }
    return ($result | ConvertTo-Json -Depth 100 -Compress)
}

switch ($Command) {
    'set-token' {
        Write-Host "ChurchTools-Login-Token fuer $BaseUrl"
        Write-Host "(ChurchTools > Personenprofil > Berechtigungen/Login-Token, oder Admin > Benutzer > Login-Token)"
        Write-Host 'Token in die Zwischenablage kopieren und hier nur ENTER druecken'
        Write-Host '(oder Token eintippen / per Rechtsklick einfuegen - Strg+V geht im verdeckten Feld oft nicht).'
        $sec = Read-Host -AsSecureString 'Token (leer = aus Zwischenablage)'
        $plain = [System.Net.NetworkCredential]::new('', $sec).Password
        # Steuerzeichen (z.B. 0x16 von Strg+V) entfernen
        $plain = ($plain -replace '[\x00-\x1F\x7F]', '').Trim()
        if (-not $plain) {
            $plain = ("$(Get-Clipboard -Raw)" -replace '[\x00-\x1F\x7F]', '').Trim()
            if ($plain) { Write-Host "Token aus Zwischenablage uebernommen ($($plain.Length) Zeichen)." }
        }
        if (-not $plain) { throw 'Kein Token erhalten - abgebrochen.' }
        if ($plain -notmatch '^[\x21-\x7E]+$' -or $plain.Length -lt 20) {
            throw "Das sieht nicht nach einem Login-Token aus ($($plain.Length) Zeichen bzw. ungueltige Zeichen). Nichts gespeichert."
        }
        Save-Token $plain
        Write-Host "Gespeichert (DPAPI-verschluesselt): $TokenFile"
        try {
            $me = (Invoke-Ct 'get' (Build-Url '/whoami' $null) $null $null) | ConvertFrom-Json
            Write-Host "Test OK - angemeldet als: $($me.data.firstName) $($me.data.lastName) (ID $($me.data.id))"
        } catch { Write-Warning "Test fehlgeschlagen: $_" }
    }
    'clear-token' {
        if (Test-Path $TokenFile) { Remove-Item $TokenFile -Confirm:$false; Write-Output 'Token geloescht.' }
        else { Write-Output 'Kein gespeicherter Token vorhanden.' }
    }
    'token-status' {
        if ($env:CHURCHTOOLS_TOKEN) { Write-Output 'Token aus Umgebungsvariable CHURCHTOOLS_TOKEN.' }
        elseif (Test-Path $TokenFile) { Write-Output "Token gespeichert: $TokenFile (geaendert $((Get-Item $TokenFile).LastWriteTime))" }
        else { Write-Output 'Kein Token gespeichert. -> ct.ps1 set-token' }
        Write-Output "Instanz: $BaseUrl"
    }
    'whoami' { Invoke-Ct 'get' (Build-Url '/whoami' $Query) $null $null }
    'info' { (Invoke-WebRequest -UseBasicParsing -Uri "$ApiUrl/info").Content }
    'get' {
        if (-not $Path) { throw 'Pfad fehlt, z.B. ct.ps1 get /persons' }
        if ($All) { Get-AllPages $Path $Query }
        else { Invoke-Ct 'get' (Build-Url $Path $Query) $null $OutFile }
    }
    { $_ -in 'post', 'put', 'patch', 'delete' } {
        if (-not $Path) { throw "Pfad fehlt, z.B. ct.ps1 $Command /pfad" }
        Invoke-Ct $Command (Build-Url $Path $Query) (Get-JsonBody) $OutFile
    }
    'describe' {
        if (-not $Path) { throw 'Pfad fehlt, z.B. ct.ps1 describe /persons/{id} GET' }
        $py = Join-Path $PSScriptRoot 'describe.py'
        $argList = @('-I', $py, $Path)
        if ($Method) { $argList += $Method }
        $argList += @('--depth', $Depth)
        & python @argList
    }
    'search' {
        if (-not $Path) { throw 'Suchbegriff fehlt' }
        Select-String -Path (Join-Path $SkillRoot 'reference\endpoints.md') -Pattern $Path -SimpleMatch |
            ForEach-Object { $_.Line }
    }
    'update-spec' {
        $target = Join-Path $SkillRoot 'reference\openapi.json'
        Invoke-WebRequest -UseBasicParsing -Uri "$BaseUrl/system/runtime/swagger/openapi.json" -OutFile $target
        $ver = (Invoke-RestMethod -Uri "$ApiUrl/info").version
        & python -I (Join-Path $PSScriptRoot 'build_index.py') $ver
    }
}
