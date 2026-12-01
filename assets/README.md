# Projektbestand

`manifest.json` indexiert den aktuellen UI-Draft, Anlagenkatalog, Eingabeschema, Regeln und Promptvorlage mit Dateigröße und SHA-256. Es enthält keine Zugangsdaten.

- **Anlagen:** `config/asset-catalog.json` mit festen IDs, Synonymen, Grundlagenverweisen und Abweichungen bei der Prüfqualifikation.
- **Länder:** `config/state-regulations.json` enthält den recherchierten Grundbestand für alle16Bundesländer. `config/state-ui-copy.json` hält die kurze deutsche Darstellung getrennt von der Fachrecherche.
- **Amtliche Dokumente:** `knowledge/sources/manifest.json` verzeichnet jeden Quellenlink und den konkreten Downloadstatus. Abrufbare Originale liegen unter `knowledge/sources/archive/` sowie den bestehenden Unterordnern. Ein Portalfehler, eine Weiterleitung oder ein reiner Link gilt nicht als vollständig abgelegter Normtext.
- **Entwurf:** `design/gebaeudecheck-ui-v2.html` ist die projektlokale Vorschau mit eingebetteten öffentlichen Fachinformationen. Es werden keine Daten an einen Server gesendet.
- **Designsystem:** `design/gebaeudecheck-style.css` ist das zentrale Stylesheet für Farben, Typografie, Überschriften, Tabellen, Buttons, Diamantlisten und den umschaltbaren Hell-/Dunkelmodus. `scripts/sync-ui-draft.py` bettet es in die eigenständige Vorschau ein und nimmt es in das Asset-Manifest auf.
- **Gebäudeschema:** `config/house-visual-builder.json` definiert Nutzungstypen, Geschossmodule, optionale Anbauten und die Markerpositionen der Bundesländer. Das Ergebnisbild entsteht deterministisch aus der Auswahl im Formular; es verwendet keine KI und keine externen Bilddateien.
- **Schriften/Bilder:** Keine externen Bild- oder Schriftdateien notwendig. Der Entwurf nutzt einen Systemschriftstapel. Hostseitige Vorschau-Icons sind noch keine mitgelieferten Produktions-Icons.

Nach Änderungen an den Recherchedateien `python scripts/build-knowledge.py` ausführen. Danach `python scripts/sync-ui-draft.py` aktualisieren lassen; optional mit `--preview` und dem autorisierten Vorschaupfad. `scripts/download-research-sources.py` lädt die bereits verzeichneten öffentlichen Quellen, optional begrenzt durch `--ids`.

Historische oder inhaltlich unvollständig bestätigte Quellen dürfen nicht allein aufgrund eines erfolgreichen Downloads als aktuelle Rechtsgrundlage automatisiert werden.
