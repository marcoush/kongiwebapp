# Recherche und verbleibende Entscheidungen

Stand: 23. November 2026. Der Auftrag betrifft den UI-Entwurf und seine vorbereitete Wissensbasis. Es gibt noch keine gestartete Next.js-App, produktive KI-Verbindung oder operative Kundendatenspeicherung.

## Fachlich geklärte Grundentscheidungen

- Der zweite Schritt heißt „Sachverständigenprüfungen einleiten“. ZÜS-Prüfungen werden als solche bezeichnet. Laboruntersuchungen, Elektrofachkraft-/Sachkundigenprüfungen und Wartung stehen getrennt unter Betreiberaufgaben.
- Die nächsten Schritte enthalten lesbare Tabellen, zunächst höchstens drei Datenzeilen; weitere Zeilen sind ein- und ausklappbar. Die separate weiterführende Planvorschau bleibt ein gekennzeichnetes Muster.
- Baujahr entfällt als Eingabefeld. Alters-, Errichtungs- oder Genehmigungsstichtage können deshalb nicht automatisch bewertet werden. Das allgemeine Baujahr würde diese rechtlichen Stichtage auch nicht zuverlässig ersetzen.
- Keine bundesweite Regel „Garage über 400m² oder Gewerbe über 200m² oder Sonderbau ⇒ Feuerwehr alle sechs Jahre“. Der Vorschlag bleibt deaktiviert; stattdessen gelten die recherchierten Landesgrundlagen und ihre jeweiligen Objektkataloge.
- Behördliche Brand-/Gefahrenverhütungsschau, bauaufsichtliche Gebäudekontrolle und technische Anlagenprüfung sind eigenständige Verfahren. Verschiedene Behörden, Auslöser und Fristen dürfen nicht gleichgesetzt werden.
- Eine nicht genannte Anlage gilt als möglicherweise nicht erfasst, nicht als nachweislich fehlend. Unscharfe Gebäudegröße beweist keine Einbaupflicht eines Aufzugs.
- Größenwörter sind qualitative Angaben. Ohne numerische Nutzfläche ist kein rechtlicher Flächenschwellen-Hit zulässig. Ja ohne Größe bedeutet unbekannt; Nein bedeutet nicht vorhanden.
- Keine tatsächliche Fälligkeit oder Überfälligkeit ohne letzte Leistungsdaten. Diese Daten bleiben aus dem Einstieg heraus und können erst in der vertieften Dienstleistung ausgewertet werden.
- Landesrechtliche Prüfverordnungen sind keine landesspezifischen DIN-Normen. Frei verfügbare Rechtsquellen werden abgelegt; geschützte Normvolltexte nur mit passender Lizenz verwenden. [DIN: Normen und Urheberrecht](https://www.din.de/de/ueber-normen-und-standards/normen-und-recht/normen-und-urheberrecht)

## Weitere bundesweite Betreiberaufgaben

Die bedingten Regeln in `config/federal-operator-rules.json` decken unter anderem Arbeitsschutz-Prüffristen, elektrische Anlagen, Trinkwasserhygiene, kraftbetätigte Türen/Tore, Feuerlöscher und regelmäßige Wartung ab. Diese Liste ist ein ausgewählter PoC-Katalog, kein vollständiges Betreiberpflichtenkataster. Die Hypothesen dienen dem Abklären weiterer relevanter Themen.

Die Regeln unterscheiden eine gesetzliche Höchstfrist, eine Regelfrist, ein Sollintervall und eine technische Empfehlung. Insbesondere darf „mindestens jährlich empfohlen“ nicht in eine allgemeine jährliche Sachverständigenpflicht umformuliert werden.

## Datenschutz und die vorgeschlagenen 30 Tage

Eine Checkbox allein stellt keine Rechtskonformität her. Zweck, Rechtsgrundlage, Empfänger, Information und tatsächliche Aufbewahrung müssen zusammenpassen. KI-Auswertung und freiwillige Kontaktanfrage getrennt behandeln; Kontaktdaten nicht an das Modell senden. Auftragsverarbeitung und mögliche Drittlandtransfers für die konkret gewählten Konten prüfen. [DSGVO](https://eur-lex.europa.eu/eli/reg/2016/679/ojv), [EU-Kommission: Einwilligung und Rechte](https://commission.europa.eu/law/law-topic/data-protection/information-individuals_en)

Für OpenAI `store:false` vorsehen. Das allein verhindert nicht sämtliche mögliche Anbieteraufbewahrung, insbesondere Missbrauchsüberwachungsdaten. Vor endgültigem Datenschutzhinweis die gewählte Projektkonfiguration dokumentieren. [OpenAI Datenkontrollen](https://developers.openai.com/api/docs/guides/your-data)

**Wichtige technische Grenze:** Das Löschen einer Zeile in einem Google Sheet entfernt deren Daten nicht garantiert aus älteren Versionen. Einzelne Revisionen nativer Sheets lassen sich laut Drive-API nicht gezielt löschen. Deshalb darf die App keine absolute Löschung aller Kopien nach 30 Tagen versprechen. [Google Drive: revisions.delete](https://developers.google.com/workspace/drive/api/reference/rest/v3/revisions/delete)

Vorgesehene Umsetzung: operative Zeilen anhand `delete_after` bereinigen; Mailkopien, Logs und Sicherungen in das Löschkonzept aufnehmen. Bei zwingender vollständiger 30-Tage-Frist eine geeignete Ablage mit überprüfbarer Versionen-/Backup-Aufbewahrung wählen oder die ganze Arbeitsdatei kontrolliert rotieren/löschen. Welche Lösung verwendet wird, ist eine Betreiberentscheidung, keine bereits implementierte Funktion.

## Technische Fragen zum späteren Aufbau

- Next.js `output: standalone`, mehrstufiger Docker-Build auf Entwicklungsrechner oder CI, Runtime ohne Build-Werkzeuge und ohne Secrets. Auf der VM nur versioniertes Image laden/starten. Architektur von Build und Ziel-VM muss passen. [Next.js Deployment](https://nextjs.org/docs/app/getting-started/deploying), [Docker Next.js](https://docs.docker.com/guides/nextjs/)
- Docker Compose betreibt App und Caddy. Nur Caddy veröffentlicht Ports80/443, die App ist intern erreichbar. Caddy-Daten für Zertifikate persistent halten; Domain/DNS und erreichbare Ports sind Voraussetzungen. [Caddy HTTPS](https://caddyserver.com/docs/automatic-https)
- API-/Sheets-/Mail-Zugang ausschließlich zur Laufzeit aus geschützten Hostdateien oder Compose-Secrets lesen. Keine `NEXT_PUBLIC_`-Variablen und keine Buildargumente für Geheimnisse. Compose-Secrets sind keine automatische Verschlüsselung der Quelldateien auf dem Host. [Docker Compose Secrets](https://docs.docker.com/compose/how-tos/use-secrets)
- Ein Vorgang hat eine zufällige Run-ID; der Kontakt-Endpunkt braucht zusätzlich ein signiertes, befristetes Zugriffstoken. Eine bekannte Run-ID allein darf keine fremde Tabellenzeile veränderbar machen.
- Sheets-Zeilen nach Run-ID finden, nicht nach dauerhaft gemerkter Zeilennummer; Sortieren und Löschen verändern Zeilennummern. Doppelklick/Retry mit derselben Run-ID abfangen. Keine Transaktionsgarantien wie bei einer Datenbank behaupten.
- Formularwerte mit `RAW` in Sheets schreiben, damit Upload-/Nutzereingaben keine Formeln ausführen. XLSX nur als Daten lesen; keine Makros, keine Formelausführung. Uploadgröße, Zeilen-/Zeichenlimits und Dateityp validieren.
- Ein fixes JSON-Ausgabeschema, versionierter Fachkontext, fachliche Anwendbarkeitskontrollen und begrenzte Wiederholungsversuche ergänzen den Prompt. Schemaeinhaltung ersetzt keine fachliche Richtigkeit.
- Mail erst nach erfolgreicher Speicherung der Kontaktanfrage senden. Versandstatus getrennt führen, Fehler erneut versuchen, keinen erfolgreichen Versand vortäuschen. Der Inhalt soll den gewünschten Run-/Kontaktbezug liefern und dem festgelegten Löschkonzept folgen.
- Öffentliches Formular mit Uploadgrenzen, serverseitiger Ratenbegrenzung und begrenztem KI-Tokenumfang betreiben. Das genaue API-Modell nach repräsentativen Testfällen auswählen; Schlüsselinhalt wurde für die Recherche nicht gelesen.

## Nicht durch Recherche ersetzbare Angaben

Domain, Ziel-VM/CPU-Architektur, Firmenname/Impressumsdaten, Kontaktpostfach, Google-Workspace-/Sheets-Ziel, Versandzugang und die verbindliche Aufbewahrungsentscheidung müssen vom Betreiber kommen. Produktive Konten wurden weder angelegt noch verbunden. Herstelleranleitungen, Baugenehmigungen, Brandschutzkonzepte, konkrete Nutzung und kommunale Anordnungen sind objektspezifisch und können durch allgemeine Landesrecherche nicht ersetzt werden.

## Prüfumfang und Restfragen

Der Länderbestand dokumentiert Fundstellen, Aktualitätsstand und explizite Restfragen pro Land. Historische Fassungen und amtliche Volltexte, die nicht erreichbar sind, werden nicht stillschweigend als aktuell bestätigt behandelt. Ein bekanntes Gesetz mit noch ungeklärtem Anlagenkatalog darf einen Klärungshinweis auslösen, aber keine definitive Pflicht, Entwarnung oder exakte Fälligkeit.
