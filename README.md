<img width="678" height="418" alt="image" src="https://github.com/user-attachments/assets/40088ebf-ffdd-4082-9186-5f55e1fa2af1" />

# User-Agent Tester

Ein kleines Python-Tool, das überprüft, wie eine Website auf verschiedene
User-Agent-Strings reagiert.

Das Skript sendet HTTP-Anfragen mit den Kennungen bekannter Suchmaschinen,
Social-Media-Crawler, SEO-Tools und Browser. Anschließend zeigt es unter
anderem den HTTP-Statuscode und mögliche Hinweise auf eine Blockierung an.

## Funktionen

- Tests für Suchmaschinen-Crawler wie Googlebot und Bingbot
- Tests für Social-Media-Crawler wie Facebook, LinkedIn und Slack
- Tests für SEO-Crawler wie AhrefsBot und SemrushBot
- Browser-Anfragen als Kontrollgruppe
- Erkennung typischer Blockierungsstatuscodes
- Erkennung möglicher Captcha- und Blockierungsseiten
- Behandlung von Timeouts und Netzwerkfehlern
- Unterstützung beliebiger URLs über die Kommandozeile
- Übersichtliche Konsolenausgabe

## Voraussetzungen

- Python 3.10 oder neuer
- Internetverbindung

## Installation

Repository klonen:

```bash
git clone https://github.com/Luis-tl/useragent_tester.git
cd useragent_tester
```

Optional eine virtuelle Python-Umgebung erstellen:

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### macOS und Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Abhängigkeiten installieren:

```bash
pip install requests
```

Alternativ kannst du eine `requirements.txt` mit folgendem Inhalt anlegen:

```text
requests>=2.32,<3
```

Danach:

```bash
pip install -r requirements.txt
```

## Verwendung

Führe das Skript mit der zu testenden URL aus:

```bash
python tester.py https://www.example.com
```

Unter macOS oder Linux kann abhängig von der Installation auch Folgendes
notwendig sein:

```bash
python3 tester.py https://www.example.com
```

Das Protokoll kann auch automatisch ergänzt werden:

```bash
python tester.py example.com
```

Das Skript verwendet in diesem Fall standardmäßig HTTPS.

## Timeout festlegen

Standardmäßig wartet das Skript bis zu zehn Sekunden auf jede Antwort.

Ein anderer Timeout kann mit `--timeout` angegeben werden:

```bash
python tester.py https://www.example.com --timeout 15
```

## Beispielausgabe

```text
Teste: https://www.example.com

User-Agent               Status   Blockiert  Bytes      Ergebnis
-----------------------------------------------------------------------------------------------
Googlebot                200      NEIN       1256       Kein offensichtlicher Block erkannt
Bingbot                  403      JA         542        HTTP 403
Twitterbot               200      NEIN       1256       Kein offensichtlicher Block erkannt
Chrome (Windows)         200      NEIN       1284       Kein offensichtlicher Block erkannt
```

## Interpretation der Ergebnisse

### `Blockiert: JA`

Das Skript hat einen möglichen Hinweis auf eine Blockierung gefunden.

Dazu gehören beispielsweise:

- HTTP `401 Unauthorized`
- HTTP `403 Forbidden`
- HTTP `406 Not Acceptable`
- HTTP `429 Too Many Requests`
- HTTP `451 Unavailable For Legal Reasons`
- Begriffe wie `Access denied`, `Captcha` oder `Unusual traffic`

### `Blockiert: NEIN`

Es wurde keine offensichtliche Blockierung erkannt.

Das bedeutet allerdings nicht zwingend, dass ein echter Crawler Zugriff auf
die Website hat.

### `Blockiert: unbekannt`

Die Anfrage konnte beispielsweise wegen eines Timeouts, DNS-Problems oder
anderen Netzwerkfehlers nicht ausgewertet werden.

## Wichtiger Hinweis

Das Tool verändert ausschließlich den HTTP-Header `User-Agent`.

Es simuliert keinen echten Googlebot, Bingbot oder anderen Crawler. Websites
können echte Bots zusätzlich anhand weiterer Eigenschaften überprüfen, zum
Beispiel:

- IP-Adresse
- Reverse-DNS-Abfrage
- TLS-Fingerabdruck
- Cookies
- JavaScript-Ausführung
- Anfrageverhalten
- Rate Limits
- Bot-Schutzsysteme und Web Application Firewalls

Das Ergebnis zeigt deshalb nur, ob eine Anfrage mit einem bestimmten
User-Agent offensichtlich anders behandelt oder blockiert wird.

## Projektstruktur

```text
useragent_tester/
├── tester.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Empfohlene `.gitignore`

```gitignore
.idea/
.vscode/
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.coverage
dist/
build/
*.egg-info/
```

## Rechtlicher und verantwortungsvoller Einsatz

Verwende das Tool nur für Websites, die du selbst betreibst oder für deren
Überprüfung du eine entsprechende Erlaubnis hast.

Führe keine aggressiven oder automatisierten Massentests gegen fremde Systeme
durch. Viele Anfragen in kurzer Zeit können Schutzmechanismen auslösen oder
gegen Nutzungsbedingungen verstoßen.

## Bekannte Einschränkungen

- Die Erkennung von Blockierungsseiten basiert teilweise auf Textmustern.
- Eine Website kann eine Blockierungsseite mit HTTP-Status `200` ausliefern.
- Dynamisch durch JavaScript erzeugte Inhalte werden nicht ausgeführt.
- Unterschiedliche Inhalte bedeuten nicht automatisch eine Blockierung.
- User-Agent-Strings können sich mit der Zeit ändern.

## Mögliche Erweiterungen

- JSON- und CSV-Ausgabe
- Export der Testergebnisse
- Parallelisierung der Anfragen
- Vergleich von Seitentitel und Response-Größe
- Prüfung mehrerer URLs
- Automatisierte Tests mit `pytest`
- GitHub Actions für Linting und Tests
- Konfigurierbare User-Agent-Datei
- Farbige Terminalausgabe

## Lizenz

Dieses Projekt kann beispielsweise unter der MIT-Lizenz veröffentlicht werden.

Lege dazu eine Datei namens `LICENSE` im Repository an.

## Autor

Luis Tocancipá
