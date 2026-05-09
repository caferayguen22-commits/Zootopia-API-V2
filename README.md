Zootopia - Animal Website Generator
Dieses Projekt nutzt die API-Ninjas Schnittstelle, um Informationen über Tiere abzurufen und eine strukturierte Webseite zu generieren.

Projektbeschreibung
Das Programm erlaubt es dem Nutzer, nach Tiernamen zu suchen. Die Daten werden von der "API-Ninjas" Schnittstelle geladen. Das Ergebnis wird in einer formatierten HTML-Datei namens animals.html gespeichert, die auf einem Design-Template basiert.

Funktionen
Multi-File Architektur: Trennung von Datenabfrage (data_fetcher.py) und Logik (animals_web_generator.py).

Sichere Konfiguration: Nutzung einer .env Datei zum Schutz des API-Keys.

Fehlerbehandlung: Anzeige einer Nachricht, falls ein Tier nicht gefunden wird.

Dynamisches Design: Automatische Erstellung von HTML-Karten für jedes gefundene Tier.

Installation
Installiere die benötigten Bibliotheken aus der requirements.txt:

Bash
pip install -r requirements.txt
Erstelle eine .env Datei im Hauptverzeichnis.

Füge deinen API-Key in die .env Datei ein:

Plaintext
key=DEIN_API_KEY_HIER
Benutzung
Um die Webseite zu generieren, führe den folgenden Befehl im Terminal aus:

Bash
python animals_web_generator.py
Gib danach den Namen eines Tieres ein. Das Programm erstellt daraufhin die Datei animals.html.

Projektstruktur
data_fetcher.py: Modul zum Abrufen der Daten von der API.

animals_web_generator.py: Hauptlogik zur Erstellung der HTML-Seite.

animals_template.html: Das CSS/HTML-Design-Template für die Ausgabe.

requirements.txt: Liste der benötigten Python-Pakete.

.env: Speicherort für den API-Key.