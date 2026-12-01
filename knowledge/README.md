# Fachinformationen für den Gebäude-Kurzcheck

Die Konfigurationsdateien sind eine vorbereitete Wissensbasis für die künftige App. Es gibt noch keinen laufenden Next.js-Server und keinen API-Aufruf. Die Gestaltungsvorschau verwendet Beispieldaten.

- `config/analysis-statuses.json`: vier pflegbare Statusstufen einschließlich Farben und Entscheidungsgrenzen.
- `config/technical-rules.json`: ausgewählte Regeln mit Geltungsbereich, Fundstelle und Quellen-ID.
- `config/state-regulations.json`: recherchierte Grundlagen aller16Bundesländer, einschließlich Bestätigungsstand und Restfragen.
- `config/federal-operator-rules.json`: ergänzende bundesweite Betreiberaufgaben mit Anwendungsbedingungen.
- `config/asset-catalog.json`:20Anlagengruppen, feste IDs, Synonyme und Ausnahmen bei der Prüfqualifikation.
- `config/input-schema.json`: vorgesehene Eingaben, ausdrücklich ohne Baujahr.
- `config/rule-candidates.json`: ungeprüfte Vorschläge, deaktiviert und vom Promptkontext ausgeschlossen.
- `prompts/building-analysis.md`: Vorlage für den späteren Server. Der Server muss die Dateien laden und die Platzhalter füllen; das Sprachmodell hat keinen eigenständigen Dateizugriff.
- `knowledge/sources/manifest.json`: amtliche Quellen und lokale Ablageorte.

Die Rohquellen dienen der Nachvollziehbarkeit und werden nicht unkontrolliert komplett in jeden Prompt geladen. Vor produktiver Nutzung sind fachliche Freigabe, Aktualitätsprüfung, Schema-Prüfung und Tests der Anwendungsbedingungen nötig. Die bisherige Online-Sichtung ist keine vollständige Rechtsprüfung.

Für alle16Bundesländer wurde ein erster Grundbestand recherchiert. Nicht vollständig bestätigte Normdetails und örtliche Sonderregeln sind als offen gekennzeichnet. NRW-Regeln gelten nicht ersatzweise bundesweit. DIN/EN/VDI können ergänzende technische Grundlagen sein, sind aber keine je Bundesland unterschiedliche DIN und nicht automatisch frei herunterladbar. Keine unbeschafften Normtexte als vorhandene Grundlage ausgeben.

Die drei nächsten Schritte enthalten lesbare Tabellen mit zunächst höchstens drei Datenzeilen und einer Ein-/Ausklappfunktion. Nur die separate weiterführende Planvorschau enthält vernebelte Musterdaten. Ein später geschütztes individuelles Analyseergebnis muss serverseitig zurückgehalten werden; CSS-Unschärfe schützt keine an den Browser ausgelieferten Inhalte.

Der projektlokale Entwurf liegt unter `design/gebaeudecheck-ui-v2.html`. `assets/manifest.json` enthält den Bestandsindex. `knowledge/research/offene-punkte.md` dokumentiert die zusätzlich recherchierten Sachfragen und die noch nötigen Betreiberentscheidungen.

Für Flächenschwellen zusätzlich Garagennutzfläche, Gewerbefläche und gegebenenfalls offen/geschlossen erheben, jeweils mit „unbekannt“. Keine Schätzung aus der Geschosszahl. Objektname bleibt optional und kann standardmäßig „Ihr Objekt“ heißen.
